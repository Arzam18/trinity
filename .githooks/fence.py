#!/usr/bin/env python3
"""Fence: nobody looks at other engines' code (owner, 3 December 2026).

The originality rule (CLAUDE.md) allows any public idea from its
published description, with the source named, and forbids looking at or
copying other engines' code, commit logs and test logs. This guard makes
the second half hard to do by accident. Claude Code runs it before every
tool call (.claude/settings.json, PreToolUse) in every session that opens
this repository: the Session, Scout, the morning check-in, the advisor.

What it checks: the addresses in a web fetch, a web search, a shell
command (curl, wget, git, gh, pip, cargo and anything else), a task given
to a helper agent, attaching a repository, and the address fields of any
connected tool.

Refused:
  - github.com and its file servers for any project that is not the
    owner's own (ayman803/...), gists, and the GitHub code search;
  - other code hosts (GitLab, Codeberg, Bitbucket, SourceForge and the
    like) and sites that serve or search their files;
  - other engines' test logs (test sites such as Stockfish's).
Allowed: everything else (the Chess Programming Wiki, papers, forums),
the owner's own repositories, and the few named downloads in EXCEPTIONS
below: programs to RUN and opening positions, never source code.

Limits, stated plainly: it cannot see code shown on an allowed page (a
snippet on the Wiki or in a paper; the rule says do not copy it), it
knows only the sites listed here, it cannot see an address that a script
builds while running, and it does nothing about what a model already
knows from its training. It is a guard against slips, not a lock: an
agent could get round it, and the rule forbids that, as for
.githooks/guard-main.py.

Self-test: python3 .githooks/fence.py --self-test
"""

import json
import re
import shlex
import sys

OWNER = "ayman803"

# Named downloads from other projects' GitHub pages that a shell command
# may fetch. Each is a program to run or a set of opening positions; none
# is a source page. Keep this list short; add to it only with a dated line
# in CLAUDE.md ("Fence").
EXCEPTIONS = [
    # Stockfish's ready-made program: the referee of loss forensics and a
    # yardstick in the move-similarity check (CLAUDE.md, originality rule,
    # exceptions kept from 13 October). Its archive also carries a source
    # folder: take out only the program (release/get_referee.sh does).
    r"github\.com/official-stockfish/stockfish/releases/download/[\w.+-]+/stockfish-[\w.+-]+\.(?:tar|zip|exe)",
    # fastchess: the program that plays test games between two engines.
    r"github\.com/disservin/fastchess/releases/download/[\w.+-]+/fastchess-[\w.+-]+\.(?:tar\.gz|tar|zip)",
    # Opening positions for test games (lists of positions, no code).
    r"github\.com/official-stockfish/books/raw/master/[\w.+-]+\.(?:epd|pgn)\.zip",
    # PowerShell, to check the PC's Windows scripts in the cloud.
    r"github\.com/powershell/powershell/releases/download/[\w.+${}-]+/powershell-[\w.+${}-]+\.tar\.gz",
]

# Other code hosts, and sites that serve or search code hosted elsewhere.
CODE_SITES = [
    (r"gitlab\.com", "GitLab"),
    (r"codeberg\.org", "Codeberg"),
    (r"bitbucket\.org", "Bitbucket"),
    (r"sourceforge\.net", "SourceForge"),
    (r"(?<![\w-])sr\.ht", "SourceHut"),
    (r"gitea\.com", "Gitea"),
    (r"gitee\.com", "Gitee"),
    (r"notabug\.org", "NotABug"),
    (r"launchpad\.net", "Launchpad"),
    (r"(?<![\w.-])(?:git|cgit|gitweb|svn|hg)\.[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}(?=[/:\s\"']|$)", "a code server"),
    (r"sourcegraph\.com", "a code search site"),
    (r"grep\.app", "a code search site"),
    (r"searchcode\.com", "a code search site"),
    (r"github\.dev", "a GitHub code viewer"),
    (r"github1s\.com", "a GitHub code viewer"),
    (r"gitingest\.com", "a GitHub code reader"),
    (r"uithub\.com", "a GitHub code reader"),
    (r"gitmcp\.io", "a GitHub code reader"),
    (r"deepwiki\.com", "a GitHub code reader"),
    (r"githack\.com", "a GitHub file server"),
    (r"jsdelivr\.net/gh/", "a GitHub file server"),
    (r"docs\.rs/[^/\s\"']+/[^/\s\"']+/src/", "a source-code page"),
    # Other engines' test logs.
    (r"tests\.stockfishchess\.org", "another engine's test log"),
    (r"chess\.grantnet\.us", "other engines' test logs"),
    (r"(?<![\w-])[a-z0-9.-]*openbench[a-z0-9.-]*\.[a-z]{2,}(?=[/:\s\"']|$)", "other engines' test logs"),
]

GITHUB = re.compile(r"((?:[a-z0-9-]+\.)*github(?:usercontent)?\.com)(?::\d+)?[:/]+([^\s\"'<>)\]|;&]*)")
API_OK = re.compile(r"^(?:repos/%s/|user(?:[/?]|$)|rate_limit(?:[/?]|$))" % OWNER)
OWN_SEARCH = re.compile(r"(?:repo:%s/|user:%s(?![\w-])|org:%s(?![\w-]))" % (OWNER, OWNER, OWNER))
GH_VALUE_FLAGS = {"-X", "--method", "-H", "--header", "-f", "--raw-field", "-F", "--field", "-q", "--jq",
                  "-t", "--template", "--input", "--hostname", "--cache", "-p", "--preview"}

RULE = ("REFUSED by the fence (CLAUDE.md, \"Fence\"; owner's rule of 3 December 2026): %s. "
        "Nobody looks at or copies other engines' code, commit logs or test logs. "
        "A public idea is read from its published description (the Chess Programming Wiki, a paper, "
        "a forum post in words) and its source is named. Allowed here: github.com/%s/... and the named "
        "downloads in .githooks/fence.py. If this command only writes text that mentions the address, "
        "use the Edit tool instead. Do not work around this guard.")


def scan(text, shell):
    """Return why this text is refused, or None. shell: the named downloads may pass."""
    low = text.lower()
    for m in GITHUB.finditer(low):
        host, rest = m.group(1), m.group(2).lstrip("/")
        shown = "%s/%s" % (host, rest[:70])
        if host.startswith("gist."):
            return "%s is a GitHub gist (code)" % shown
        if not rest:
            continue                      # the site named without any project
        if host == "api.github.com":
            if API_OK.match(rest):
                continue
            if rest.startswith("search/") and OWN_SEARCH.search(low):
                continue
            return "%s is GitHub data that is not Trinity's own" % shown
        owner = rest.split("/")[0]
        if owner.endswith(".git"):
            owner = owner[:-4]
        if owner == OWNER:
            continue
        if shell and host in ("github.com", "www.github.com"):
            if any(re.match(p + r"$", "github.com/" + rest) for p in EXCEPTIONS):
                continue
        return "%s is another project's page on GitHub" % shown
    for pattern, what in CODE_SITES:
        m = re.search(pattern, low)
        if m:
            return "%s is %s" % (m.group(0), what)
    return None


def gh_words(command):
    try:
        return shlex.split(command, comments=False, posix=True)
    except ValueError:
        # A long command whose quotes do not pair up (a text block with an
        # apostrophe in it): split on spaces and drop the quotes around
        # each word, so a quoted address is still compared as written.
        return [w.strip("\"'") for w in command.split()]


def scan_gh(command):
    """The GitHub command-line tool names projects without a web address."""
    words = gh_words(command)
    for i, w in enumerate(words):
        if w != "gh" and not w.endswith("/gh"):
            continue
        args = []
        for x in words[i + 1:]:
            if x in ("|", "||", "&&", ";", "&", ")", "}", "do", "done", "then", "fi"):
                break
            args.append(x)
        if not args:
            continue
        if args[0] == "api":
            endpoint, skip = None, False
            for a in args[1:]:
                if skip:
                    skip = False
                elif a in GH_VALUE_FLAGS:
                    skip = True
                elif not a.startswith("-"):
                    endpoint = a
                    break
            if endpoint is None:
                continue
            e = re.sub(r"^https?://api\.github\.com", "", endpoint.lower()).lstrip("/")
            if API_OK.match(e):
                continue
            if e.startswith("search/") and OWN_SEARCH.search(command.lower()):
                continue
            return "\"gh api %s\" reads GitHub data that is not Trinity's own" % endpoint[:70]
        if args[0] in ("search", "gist", "browse", "codespace"):
            return "\"gh %s\" searches or opens code outside Trinity's own repositories" % args[0]
        for j, a in enumerate(args):
            value = None
            if a in ("-R", "--repo") and j + 1 < len(args):
                value = args[j + 1]
            elif a.startswith("--repo="):
                value = a[7:]
            elif j == 2 and args[0] == "repo" and not a.startswith("-"):
                value = a
            if value is not None:
                v = re.sub(r"^(?:https?://)?(?:www\.)?github\.com/", "", value.lower())
                if not v.startswith(OWNER + "/"):
                    return "\"gh\" is pointed at %s, which is not one of Trinity's own repositories" % value[:70]
    return None


ADDRESS_KEYS = {"url", "urls", "uri", "link", "href", "source_url", "repo_url", "repository", "repo", "query", "q"}


def strings(value, keys=None, key=None):
    """All strings in a tool's input (optionally only under address-like keys)."""
    if isinstance(value, str):
        if keys is None or (key or "").lower() in keys:
            yield value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from strings(v, keys, k)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v, keys, key)


def check(tool, data):
    """Why this tool call is refused, or None."""
    if not isinstance(data, dict):
        return None
    if tool == "Bash":
        command = str(data.get("command", ""))
        return scan(command, True) or scan_gh(command)
    if tool == "WebSearch":
        # A search may name code hosts as sites to leave OUT (blocked_domains);
        # that keeps results away from them, so only the rest is checked.
        data = {k: v for k, v in data.items() if k != "blocked_domains"}
        # A search aimed at GitHub as a whole names no project; refuse it too.
        aimed = [str(d) for d in (data.get("allowed_domains") or [])]
        aimed += re.findall(r"site:(\S+)", str(data.get("query", "")))
        for d in aimed:
            host = re.sub(r"^(?:https?://)?(?:www\.)?", "", d.lower()).split("/")[0]
            if re.search(r"(?:^|\.)github(?:usercontent)?\.com$", host) and not d.lower().rstrip("/").endswith("/" + OWNER) \
                    and ("/" + OWNER + "/") not in d.lower():
                return "a search aimed at GitHub (%s)" % d[:60]
    if tool in ("WebFetch", "WebSearch", "Agent", "Task"):
        for s in strings(data):
            why = scan(s, False) or (scan_gh(s) if tool in ("Agent", "Task") else None)
            if why:
                return why
        return None
    if tool.startswith("mcp__"):
        owner = data.get("owner")
        name = tool.rsplit("__", 1)[-1]
        if isinstance(owner, str) and owner.lower() != OWNER and (
                name in ("add_repo", "register_repo_root", "subscribe_pr_activity") or tool.lower().startswith("mcp__github")):
            return "%s/%s is not one of Trinity's own repositories" % (owner[:40], str(data.get("repo", ""))[:40])
        if tool.lower().startswith("mcp__github") and name.startswith("search") and not OWN_SEARCH.search(
                " ".join(strings(data)).lower()):
            return "a GitHub search outside Trinity's own repositories"
        for s in strings(data, ADDRESS_KEYS):
            why = scan(s, False)
            if why:
                return why
    return None


def self_test():
    sf = "https://github.com/official-stockfish/Stockfish"
    cases = [
        # (refused?, tool, input, what the case is)
        (True, "WebFetch", {"url": sf + "/blob/master/src/search.cpp"}, "another engine's source file"),
        (True, "WebFetch", {"url": sf}, "another engine's project page"),
        (True, "WebFetch", {"url": sf + "/commits/master"}, "another engine's commit log"),
        (True, "WebFetch", {"url": "https://raw.githubusercontent.com/official-stockfish/Stockfish/master/src/search.cpp"}, "raw file server"),
        (True, "WebFetch", {"url": sf + "/releases/download/sf_18/stockfish-ubuntu-x86-64-avx2.tar"}, "the named download, but read as a page"),
        (True, "WebFetch", {"url": "https://web.archive.org/web/2026/https://github.com/someone/engine/blob/main/src/eval.rs"}, "a code page through an archive"),
        (True, "WebFetch", {"url": "https://gist.github.com/someone/abcdef"}, "a gist"),
        (True, "WebFetch", {"url": "https://gitlab.com/someone/engine/-/blob/main/search.c"}, "GitLab"),
        (True, "WebFetch", {"url": "https://codeberg.org/someone/engine"}, "Codeberg"),
        (True, "WebFetch", {"url": "https://sourceforge.net/p/someengine/code/ci/master/tree/"}, "SourceForge"),
        (True, "WebFetch", {"url": "https://cdn.jsdelivr.net/gh/someone/engine@main/src/search.rs"}, "a GitHub file server"),
        (True, "WebFetch", {"url": "https://sourcegraph.com/search?q=late+move+reductions"}, "code search site"),
        (True, "WebFetch", {"url": "https://tests.stockfishchess.org/tests"}, "another engine's test log"),
        (True, "WebFetch", {"url": "https://docs.rs/someengine/1.0.0/src/someengine/search.rs.html"}, "source view"),
        (True, "WebSearch", {"query": "site:github.com/official-stockfish/Stockfish history pruning"}, "a search aimed at a code host"),
        (True, "Bash", {"command": "git clone https://github.com/someone/engine.git /tmp/e"}, "cloning another engine"),
        (True, "Bash", {"command": "git clone git@github.com:someone/engine.git"}, "cloning over ssh"),
        (True, "Bash", {"command": "curl -sL " + sf + "/archive/refs/tags/sf_18.tar.gz -o sf-src.tar.gz"}, "Stockfish's SOURCE archive"),
        (True, "Bash", {"command": "curl -s https://api.github.com/repos/someone/engine/contents/src"}, "GitHub data of another project"),
        (True, "Bash", {"command": "curl -s 'https://api.github.com/search/code?q=futility+language:rust'"}, "GitHub code search by address"),
        (True, "Bash", {"command": "gh api repos/someone/engine/contents/src/search.rs --jq .content"}, "gh on another project"),
        (True, "Bash", {"command": "gh api -X GET search/code -f q='null move pruning language:rust'"}, "gh code search everywhere"),
        (True, "Bash", {"command": "cd /tmp && gh repo clone someone/engine"}, "gh clone of another project"),
        (True, "Bash", {"command": "gh release download -R someone/engine v1.0"}, "gh pointed at another project"),
        (True, "Bash", {"command": "pip install git+https://gitlab.com/someone/engine.git"}, "installing from a code host"),
        (True, "Bash", {"command": "wget https://github.com/$OWNER/$REPO/archive/main.zip"}, "an address that cannot be checked"),
        (True, "Agent", {"prompt": "Read https://github.com/someone/engine/blob/main/src/search.rs and summarise it"}, "handing the fetch to a helper"),
        (True, "mcp__Claude_Code_Remote__add_repo", {"owner": "someone", "repo": "engine"}, "attaching another repository"),
        (True, "mcp__Claude_Code_Remote__create_session", {"source_url": "https://github.com/someone/engine", "prompt": "x"}, "a session on another repository"),
        (True, "mcp__Claude_Browser__navigate", {"url": "https://github.com/someone/engine"}, "a browser tool"),
        (False, "WebFetch", {"url": "https://www.chessprogramming.org/Late_Move_Reductions"}, "the Chess Programming Wiki"),
        (False, "WebFetch", {"url": "https://arxiv.org/abs/2209.01506"}, "a paper"),
        (False, "WebFetch", {"url": "https://talkchess.com/viewtopic.php?t=12345"}, "a forum post"),
        (False, "WebFetch", {"url": "https://computerchess.org.uk/ccrl/4040/"}, "the CCRL list"),
        (False, "WebFetch", {"url": "https://github.com/ayman803/trinity/blob/main/src/search.rs"}, "Trinity's own code"),
        (False, "WebFetch", {"url": "https://code.claude.com/docs/en/hooks"}, "Claude's documentation"),
        (False, "WebSearch", {"query": "late move reductions chessprogramming wiki"}, "an ordinary search"),
        (False, "WebSearch", {"query": "material scaling of a network evaluation", "blocked_domains": ["github.com", "gitlab.com"]}, "a search that leaves code hosts OUT"),
        (True, "WebSearch", {"query": "history pruning", "allowed_domains": ["github.com"]}, "a search limited TO a code host"),
        (True, "WebSearch", {"query": "site:github.com history pruning rust engine"}, "a search aimed at GitHub as a whole"),
        (False, "WebSearch", {"query": "site:github.com/ayman803/trinity runner design"}, "a search inside Trinity's own pages"),
        (False, "Bash", {"command": "git clone https://github.com/ayman803/trinity-results.git r"}, "Trinity's results repository"),
        (False, "Bash", {"command": "git -c user.name=ayman803 -c user.email=7761579+ayman803@users.noreply.github.com commit -q -m 'x' && git push origin main"}, "an ordinary commit and push"),
        (False, "Bash", {"command": "gh api \"repos/ayman803/trinity/actions/runs?per_page=5\" --jq '.workflow_runs[].id'"}, "gh on Trinity"),
        (False, "Bash", {"command": "gh api -X GET search/code -f q='Test-SleepNow repo:ayman803/trinity'"}, "a search inside Trinity"),
        (False, "Bash", {"command": "python3 - <<'EOF'\ns = \'\'\'other engines' formulas\'\'\'\nEOF\ngh api \"repos/ayman803/trinity/actions/runs?per_page=2\" --jq '.workflow_runs[].id'"}, "gh on Trinity after a text block with a lone apostrophe"),
        (True, "Bash", {"command": "python3 - <<'EOF'\ns = \'\'\'other engines' formulas\'\'\'\nEOF\ngh api \"repos/someone/engine/contents/src\" --jq .content"}, "gh on another project after such a text block"),
        (False, "Bash", {"command": "curl -sSL -o t https://github.com/ayman803/trinity/releases/download/v1.2.0/trinity-1.2.0-linux-x86-64-v3"}, "Trinity's own release file"),
        (False, "Bash", {"command": "cargo build --release && ./target/release/trinity bench | tail -1"}, "building Trinity"),
        (False, "Bash", {"command": "pip install chess==1.10.0"}, "a Python package"),
        (False, "Bash", {"command": "grep -n OpenBench .github/workflows/ci.yml; ls .git; cat release/get_referee.sh"}, "ordinary local commands"),
        (False, "Bash", {"command": "curl -sSL -o sf.tar " + sf + "/releases/download/sf_18/stockfish-ubuntu-x86-64-avx2.tar"}, "NAMED DOWNLOAD: the referee program"),
        (False, "Bash", {"command": "curl -sSL -o fc.tar https://github.com/Disservin/fastchess/releases/download/v1.4.0-alpha/fastchess-linux-x86-64.tar"}, "NAMED DOWNLOAD: the match program"),
        (False, "Bash", {"command": "curl -sSL -o b.zip https://github.com/official-stockfish/books/raw/master/8moves_v3.pgn.zip"}, "NAMED DOWNLOAD: opening positions"),
        (False, "mcp__Claude_Code_Remote__add_repo", {"owner": "ayman803", "repo": "trinity-results"}, "attaching Trinity's results"),
        (False, "Write", {"file_path": "x.md", "content": "see https://github.com/someone/engine"}, "writing text is not fetching"),
        (False, "Edit", {"file_path": "README.md", "old_string": "a", "new_string": "https://gitlab.com/x/y"}, "editing text is not fetching"),
    ]
    bad = 0
    for refused, tool, data, what in cases:
        why = check(tool, data)
        ok = (why is not None) == refused
        bad += not ok
        print("%s %-8s %-38s %s" % ("ok  " if ok else "FAIL", "refused" if why else "allowed", tool[-38:], what))
    print("%d checks, %d wrong" % (len(cases), bad))
    return 1 if bad else 0


def main():
    if "--self-test" in sys.argv:
        return self_test()
    try:
        event = json.load(sys.stdin)
        why = check(str(event.get("tool_name", "")), event.get("tool_input"))
    except Exception as error:            # a fault in the guard must not stop all work
        print("Fence could not check this call (%s); tell the Session." % error, file=sys.stderr)
        return 1
    if why:
        print(RULE % (why, OWNER), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
