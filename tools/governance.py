#!/usr/bin/env python3
"""Contributor votes: decide whether a pull request may merge, and merge it.

The rules are in GOVERNANCE.md. In short:
- ordinary pull requests (your own projects/<you>/ folder, a new question, new
  manuscript files) merge once the checks pass;
- guarded ones (shared tooling, .github/, the website, anything else
  outside your own folder) need approvals from eligible contributors and 72
  hours with the latest commit unchanged;
- rule changes (GOVERNANCE.md, AGENTS.md, README.md, the licences, datasets/,
  the checks and this vote counter) need a majority of active contributors and
  7 days;
- anyone who has contributed can comment /hold with a reason to stop a merge until
  a vote clears it, and /unhold to lift their own hold. A hold lapses after 14 days
  unless a second person backs it (for a manuscript, someone signed on).

An eligible contributor has a GitHub account at least 180 days old and a
commit on main at least 14 days old. The repository owner and bots never vote.
Approvals are pull request reviews marked "Approve" on the latest commit.
Objections are "Request changes" reviews and /hold comments from eligible
contributors; a vote clears them when approvals are at least twice the
objections and meet the bar for the level.

This tool never checks out or runs a pull request's code. It reads the GitHub
API, sets a "Contributor vote" commit status, keeps one comment up to date on
the pull request, grants the `infra` label once a vote passes (so the checks
allow shared files), and merges when the vote has passed and the checks are
green. Nothing a vote does can turn off the data guard: the checks refuse data
files whatever the labels.

Usage (GitHub Actions sets GH_TOKEN and GITHUB_REPOSITORY):
  python3 tools/governance.py --pr 12      one pull request
  python3 tools/governance.py --sha <sha>  the open pull request at that commit
  python3 tools/governance.py --all        every open pull request
  add --dry-run to print the decision and change nothing.
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

from commons import dataset_header

API = "https://api.github.com"
CONTEXT = "Contributor vote"
MARKER = "<!-- contributor-vote -->"
AI_RANK = {"allowed": 0, "check the terms": 1, "barred": 2}
REQUIRED_CHECKS = ("Folders, questions, pre-registrations, data and secrets", "Tool tests")
ACCOUNT_DAYS = 180
FIRST_COMMIT_DAYS = 14
ACTIVE_DAYS = 180
SIGN_ON_DAYS = 182  # a sign-on stops counting after six months with no merged edit to that manuscript
WAIT = {"ordinary": dt.timedelta(0), "guarded": dt.timedelta(hours=72), "rules": dt.timedelta(days=7)}
RULE_FILES = {"README.md", "AGENTS.md", "GOVERNANCE.md", "LICENSE", "LICENSES.md",
              "tools/governance.py", "tools/check_pr.py", "tools/commons.py",
              ".github/workflows/automerge.yml", ".github/workflows/checks.yml"}
HOLD = re.compile(r"^\s*/(hold|unhold)\b[ \t:,-]*(.*)$", re.I | re.M)
HOLD_DAYS = 14  # a hold lapses after this unless a second person backs it
WRITTEN = re.compile(r"^\s*Written by:\s*(AI|human|mixed)\b", re.I | re.M)


def parse_time(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def is_bot(login, kind=""):
    return login.endswith("[bot]") or kind == "Bot"


# ---------- pure decisions (tested without GitHub) ----------

MANUSCRIPT = re.compile(r"^manuscripts/([^/]+)/(.*)$")
CONCLUDING = re.compile(r"abstract|conclusion|summary", re.I)


def concluding_lines(text):
    """Line numbers (1-based) that sit under an abstract, summary or conclusions heading."""
    out, inside = set(), False
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("#"):
            inside = bool(CONCLUDING.search(line))
        elif inside:
            out.add(i)
    return out


def removed_lines(patch):
    """Old-file line numbers a unified diff removes or replaces."""
    out, old = set(), 0
    for line in (patch or "").splitlines():
        m = re.match(r"^@@ -(\d+)", line)
        if m:
            old = int(m.group(1))
        elif line.startswith("-"):
            out.add(old)
            old += 1
        elif not line.startswith("+"):
            old += 1
    return out


def requirements(files, author, added_dataset_access=None, base_texts=None):
    """What a pull request needs before it merges, from its changed files.

    files: [{"status", "filename", "additions", "deletions", "patch"}]; base_texts: {path: text on the
    base branch} for changed manuscripts. Returns (requirements, why): requirements is a sorted list of
    ("guarded" | "rules", "") and ("big" | "version", <manuscript>); an empty list means an ordinary
    pull request.
    """
    added_dataset_access, base_texts = added_dataset_access or {}, base_texts or {}
    reqs, why = set(), []
    for f in files:
        status, path = f.get("status", "modified"), f["filename"]
        m = MANUSCRIPT.match(path)
        if path in RULE_FILES:
            reqs.add(("rules", "")); why.append(f"{path} holds the rules")
        elif path.startswith("datasets/"):
            if not (status == "added" and path.endswith(".md") and added_dataset_access.get(path) == "restricted"):
                reqs.add(("rules", "")); why.append(f"{path} sets what data may be shared")
        elif m:
            name, sub = m.groups()
            if sub.startswith("versions/") and status == "added":
                reqs.add(("version", name)); why.append(f"{path} releases a version")
            elif sub == "manuscript.md" and status != "added":
                big = []
                if status in ("removed", "renamed"):
                    big.append(f"{path} is {status}")
                if removed_lines(f.get("patch")) & concluding_lines(base_texts.get(path, "")):
                    big.append(f"{name}'s abstract, summary or conclusions change")
                if big:
                    reqs.add(("big", name)); why += big
        elif path.startswith(f"projects/{author}/") or path.startswith("priorities/"):
            continue
        else:
            reqs.add(("guarded", "")); why.append(f"{path} is shared")
    return sorted(reqs), why


def level_of(files, author, added_dataset_access=None):
    """The strictest repository-wide level (ordinary, guarded or rules), for summaries."""
    files = [f if isinstance(f, dict) else {"status": f[0], "filename": f[1]} for f in files]
    reqs, why = requirements(files, author, added_dataset_access)
    kinds = {k for k, _ in reqs}
    level = "rules" if "rules" in kinds else "guarded" if kinds & {"guarded"} else "ordinary"
    return level, why


def votes(reviews, comments, head_sha, author, eligible, contributors, owner, now=None, backers=None):
    """Approvals, objections and holds from reviews and comments, one voice per account."""
    latest = {}
    for r in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        login = (r.get("user") or {}).get("login", "")
        if r.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[login] = r
    approvals, objections = set(), set()
    for login, r in latest.items():
        if login == author or login == owner or login not in eligible:
            continue
        if r["state"] == "APPROVED" and r.get("commit_id") == head_sha:
            approvals.add(login)
        elif r["state"] == "CHANGES_REQUESTED":
            objections.add(login)
    # A hold needs a reason on the same line, and lapses HOLD_DAYS after that person's first /hold on the
    # pull request, unless a second person who may back it (for a manuscript, someone signed on) holds too.
    holds, first = {}, {}
    for c in sorted(comments, key=lambda c: c.get("created_at") or ""):
        login = (c.get("user") or {}).get("login", "")
        if is_bot(login, (c.get("user") or {}).get("type", "")):
            continue
        found = HOLD.findall(c.get("body") or "")
        if not found:
            continue
        word, reason = found[-1]
        if word.lower() == "unhold":
            holds[login] = False
        elif reason.strip():
            holds[login] = True
            first.setdefault(login, parse_time(c["created_at"]) if c.get("created_at") else None)
    open_holds = {l for l, on in holds.items() if on and (l in contributors or l == author)}
    backing = open_holds & (contributors if backers is None else set(backers))
    if now is not None and len(backing) < 2:
        open_holds = {l for l in open_holds
                      if first.get(l) is None or now - first[l] <= dt.timedelta(days=HOLD_DAYS)}
    active_holds = open_holds
    objections |= {l for l in active_holds if l in eligible and l != owner}
    approvals -= objections
    return approvals, objections, active_holds


def active_sign_ons(signed, recent_commits):
    """The signed-on accounts that have had an edit to the manuscript merged recently."""
    authors = {((c.get("author") or {}).get("login") or "").lower() for c in recent_commits}
    return {s for s in signed if s.lower() in authors}


def tally(reqs, approvals, objections, holds, eligible, active, signed_on, author, first_seen, now, hold_label=False):
    """Whether every requirement is met, with a one-line reason."""
    reqs = list(reqs)
    if holds and not reqs:
        reqs = [("guarded", "")]
    if hold_label:
        return {"level": "held", "passed": False, "reason": "the hold label is on", "approvals": [], "objections": []}
    if not reqs:
        return {"level": "ordinary", "passed": True, "reason": "ordinary pull request: merges when the checks pass",
                "approvals": [], "objections": []}
    reasons, levels = [], []
    for kind, name in reqs:
        if kind == "guarded":
            voters, label = eligible - {author}, "contributors"
        elif kind == "rules":
            voters, label = active - {author}, "active contributors"
        else:
            voters, label = (signed_on.get(name, set()) & eligible) - {author}, f"people signed on to {name}"
        if kind in ("guarded", "big"):
            need, wait = min(2, max(1, len(voters))), WAIT["guarded"]
        elif kind == "version":
            need, wait = 1, WAIT["rules"]  # counted among those who vote, so idle sign-ups can't stall it
        else:
            need, wait = max(1, len(voters) // 2 + 1), WAIT["rules"]
        a = len(approvals & voters)
        o = len(objections & (voters if kind in ("big", "version") else eligible))
        what = kind if not name else f"{kind} ({name})"
        levels.append(what)
        if not voters:
            reasons.append(f"{what}: no eligible {label} can vote yet")
            continue
        if a < need:
            reasons.append(f"{what}: {a} of {need} approvals from {label}")
        if kind in ("big", "version"):
            if o and a <= o:
                reasons.append(f"{what}: {o} objection(s) need more approvals than objections")
        elif a < 2 * o:
            reasons.append(f"{what}: {o} objection(s) need at least {2 * o} approvals")
        if kind == "version" and holds:
            reasons.append(f"{what}: a version needs no open /hold")
        left = first_seen + wait - now
        if left > dt.timedelta(0):
            reasons.append(f"{what}: {int(left.total_seconds() // 3600) + 1} more hour(s) of waiting")
    passed = not reasons
    reason = ("vote passed for " + ", ".join(levels)) if passed else "; ".join(reasons)
    return {"level": ", ".join(levels), "passed": passed, "reason": reason,
            "approvals": sorted(approvals), "objections": sorted(objections)}


def people(commits, accounts, now, owner):
    """contributors, eligible, active from main's commits and account creation dates."""
    first, last = {}, {}
    for c in commits:
        login = (c.get("author") or {}).get("login")
        kind = (c.get("author") or {}).get("type", "")
        if not login or is_bot(login, kind):
            continue
        when = parse_time(c["commit"]["committer"]["date"])
        first[login] = min(first.get(login, when), when)
        last[login] = max(last.get(login, when), when)
    contributors = set(first)
    eligible = set()
    for login in contributors:
        if login == owner:
            continue
        created = accounts.get(login)
        if created is None:
            continue
        if now - created >= dt.timedelta(days=ACCOUNT_DAYS) and now - first[login] >= dt.timedelta(days=FIRST_COMMIT_DAYS):
            eligible.add(login)
    active = {l for l in eligible if now - last[l] <= dt.timedelta(days=ACTIVE_DAYS)}
    return contributors, eligible, active


def checks_green(check_runs):
    by_name = {}
    for r in check_runs:
        by_name.setdefault(r["name"], []).append(r)
    for name in REQUIRED_CHECKS:
        runs = by_name.get(name, [])
        if not runs:
            return False
        newest = max(runs, key=lambda r: r.get("started_at") or "")
        if newest.get("status") != "completed" or newest.get("conclusion") not in ("success", "neutral", "skipped"):
            return False
    failed = [r for r in check_runs if r.get("status") == "completed"
              and r.get("conclusion") in ("failure", "cancelled", "timed_out", "action_required")
              and r["name"] in REQUIRED_CHECKS]
    return not failed


# ---------- GitHub ----------

class Api:
    def __init__(self, repo, token):
        self.repo, self.token = repo, token

    def call(self, method, path, body=None):
        url = path if path.startswith("http") else API + path.replace("{repo}", self.repo)
        req = urllib.request.Request(url, method=method,
                                     data=json.dumps(body).encode() if body is not None else None)
        req.add_header("Authorization", f"Bearer {self.token}")
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            return json.loads(data) if data else None

    def get(self, path):
        return self.call("GET", path)

    def pages(self, path, key=None, limit=30):
        out = []
        sep = "&" if "?" in path else "?"
        for page in range(1, limit + 1):
            batch = self.get(f"{path}{sep}per_page=100&page={page}")
            items = batch[key] if key else batch
            out += items
            if len(items) < 100:
                break
        return out


def comment_text(result, why, repo):
    lines = [MARKER, f"**Contributor vote:** {result['reason']}.", ""]
    if why:
        lines.append("Why this level: " + "; ".join(sorted(set(why))[:5]) + ".")
    lines += ["", f"Rules: [GOVERNANCE.md](https://github.com/{repo}/blob/main/GOVERNANCE.md). Approve with a review on the latest commit; "
              "comment `/hold` with a reason to stop a merge (it lapses after 14 days unless a second person holds too) "
              "and `/unhold` to lift your own hold. This comment updates itself."]
    return "\n".join(lines)


def decide(api, number, now, dry=False, people_cache=None, out=print):
    pr = api.get(f"/repos/{{repo}}/pulls/{number}")
    if pr["state"] != "open":
        return None
    author, sha = pr["user"]["login"], pr["head"]["sha"]
    owner = api.repo.split("/")[0]
    labels = {l["name"] for l in pr.get("labels", [])}
    files = api.pages(f"/repos/{{repo}}/pulls/{number}/files")
    access = {}  # a new dataset note needs no vote only if it is restricted and no looser than the one before
    for status, path in [(f["status"], f["filename"]) for f in files]:
        if status == "added" and path.startswith("datasets/") and path.endswith(".md"):
            try:
                raw = api.get(f"/repos/{{repo}}/contents/{urllib.parse.quote(path)}?ref={sha}")
                new = dataset_header(base64.b64decode(raw["content"]).decode("utf-8", "replace"))
                folder = path.rsplit("/", 1)[0]
                try:
                    listing = api.get(f"/repos/{{repo}}/contents/{urllib.parse.quote(folder)}?ref={pr['base']['sha']}")
                    older = sorted(x["path"] for x in listing if x["path"].endswith(".md") and x["path"] < path)
                except urllib.error.HTTPError:
                    older = []
                old = {}
                if older:
                    raw = api.get(f"/repos/{{repo}}/contents/{urllib.parse.quote(older[-1])}?ref={pr['base']['sha']}")
                    old = dataset_header(base64.b64decode(raw["content"]).decode("utf-8", "replace"))
                looser = AI_RANK.get(new.get("ai_tools"), 0) < AI_RANK.get(old.get("ai_tools"), 0)
                access[path] = "loosens" if looser else new.get("access", "")
            except urllib.error.HTTPError:
                pass
    base_texts = {}
    for f in files:
        if f["filename"].endswith("/manuscript.md") and f["status"] == "modified":
            try:
                raw = api.get(f"/repos/{{repo}}/contents/{urllib.parse.quote(f['filename'])}?ref={pr['base']['sha']}")
                base_texts[f["filename"]] = base64.b64decode(raw["content"]).decode("utf-8", "replace")
            except (urllib.error.HTTPError, KeyError):
                pass
    reqs, why = requirements(files, author, access, base_texts)
    signed_on = {}
    since = (now - dt.timedelta(days=SIGN_ON_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for kind, name in reqs:
        if name and name not in signed_on:
            try:
                listing = api.get(f"/repos/{{repo}}/contents/manuscripts/{name}/people?ref={pr['base']['ref']}")
                signed = {x["name"][:-3] for x in listing if x["name"].endswith(".md")}
            except urllib.error.HTTPError:
                signed = set()
            # A sign-on counts while its account has had an edit to this manuscript merged in the last
            # SIGN_ON_DAYS (joining is one), so a crowd of idle sign-ups can't hold a manuscript up.
            recent = api.pages(f"/repos/{{repo}}/commits?sha={pr['base']['ref'] or 'main'}"
                               f"&path=manuscripts/{name}&since={since}")
            signed_on[name] = active_sign_ons(signed, recent)
    if people_cache is None or "commits" not in people_cache:
        commits = api.pages("/repos/{repo}/commits?sha=" + (pr["base"]["ref"] or "main"))
        logins = {(c.get("author") or {}).get("login") for c in commits} - {None}
        logins = {l for l in logins if not is_bot(l)}
        accounts = {}
        for login in sorted(logins):
            try:
                accounts[login] = parse_time(api.get(f"/users/{login}")["created_at"])
            except urllib.error.HTTPError:
                pass
        if people_cache is not None:
            people_cache.update(commits=commits, accounts=accounts)
    else:
        commits, accounts = people_cache["commits"], people_cache["accounts"]
    contributors, eligible, active = people(commits, accounts, now, owner)
    reviews = api.pages(f"/repos/{{repo}}/pulls/{number}/reviews")
    comments = api.pages(f"/repos/{{repo}}/issues/{number}/comments")
    backers = set().union(*signed_on.values()) if signed_on else None
    approvals, objections, holds = votes(reviews, comments, sha, author, eligible, contributors, owner,
                                         now=now, backers=backers)
    suites = api.get(f"/repos/{{repo}}/commits/{sha}/check-suites").get("check_suites", [])
    seen = [parse_time(s["created_at"]) for s in suites if s.get("created_at")]
    first_seen = max(min(seen) if seen else now, parse_time(pr["created_at"]))
    result = tally(reqs, approvals, objections, holds, eligible, active, signed_on, author,
                   first_seen, now, hold_label="hold" in labels)
    if pr.get("draft"):
        result.update(passed=False, reason="draft pull request")
    runs = api.get(f"/repos/{{repo}}/commits/{sha}/check-runs?per_page=100").get("check_runs", [])
    green = checks_green(runs)
    out(f"#{number} @{author}: {result['reason']}; checks {'green' if green else 'not green yet'}")
    if dry:
        return result
    try:
        api.call("POST", f"/repos/{{repo}}/statuses/{sha}",
                 {"state": "success" if result["passed"] else "pending", "context": CONTEXT,
                  "description": result["reason"][:139]})
        text = comment_text(result, why, api.repo)
        mine = [c for c in comments if MARKER in (c.get("body") or "")]
        if reqs or holds or mine:
            if mine:
                if mine[-1]["body"] != text:
                    api.call("PATCH", mine[-1]["url"], {"body": text})
            else:
                api.call("POST", f"/repos/{{repo}}/issues/{number}/comments", {"body": text})
        if not result["passed"]:
            return result
        if any(k in ("guarded", "rules") for k, _ in reqs) and "infra" not in labels:
            # The vote grants the infra label; the checks rerun with it and the next pass merges.
            api.call("POST", f"/repos/{{repo}}/issues/{number}/labels", {"labels": ["infra"]})
            wf = api.get(f"/repos/{{repo}}/actions/workflows/checks.yml/runs?head_sha={sha}&per_page=1")
            if wf.get("workflow_runs"):
                api.call("POST", f"/repos/{{repo}}/actions/runs/{wf['workflow_runs'][0]['id']}/rerun")
            out(f"#{number}: vote passed, infra granted, checks rerunning")
            return result
        if not green:
            return result
        written = WRITTEN.search(pr.get("body") or "")
        message = f"{pr.get('title', '')} (#{number})"
        body = {"merge_method": "squash", "sha": sha, "commit_title": message}
        if written:
            body["commit_message"] = f"Written-by: {written.group(1).lower()}"
        api.call("PUT", f"/repos/{{repo}}/pulls/{number}/merge", body)
        out(f"#{number}: merged")
        for wf, inputs in (("maintain.yml", {}), ("manuscripts.yml", {})):
            try:
                api.call("POST", f"/repos/{{repo}}/actions/workflows/{wf}/dispatches", {"ref": "main", "inputs": inputs})
            except urllib.error.HTTPError:
                pass
    except urllib.error.HTTPError as e:
        # A run started by a fork's review has a read-only token; the scheduled run catches up.
        out(f"#{number}: could not write ({e.code}); the next scheduled run will retry")
    return result


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pr", type=int)
    g.add_argument("--sha")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    repo, token = os.environ.get("GITHUB_REPOSITORY", ""), os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
    if not repo or not token:
        sys.exit("needs GITHUB_REPOSITORY and GH_TOKEN")
    api = Api(repo, token)
    now = dt.datetime.now(dt.timezone.utc)
    if a.pr:
        numbers = [a.pr]
    else:
        open_prs = api.pages("/repos/{repo}/pulls?state=open")
        numbers = [p["number"] for p in open_prs if a.all or p["head"]["sha"] == a.sha]
    cache = {}
    for n in numbers:
        decide(api, n, now, dry=a.dry_run, people_cache=cache)


if __name__ == "__main__":
    main()
