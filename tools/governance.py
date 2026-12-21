#!/usr/bin/env python3
"""Contributor votes: decide whether a pull request may merge, and merge it.

The rules are in GOVERNANCE.md. In short:
- a contributor is any account with at least one change merged into main;
- most pull requests merge as soon as the checks pass, and anyone can undo a
  merged change with /revert;
- one yes: an account's first change to the repository, and starting a new
  manuscript, each need an approval from one contributor other than the author,
  or 7 days with no objection;
- a manuscript's corresponding author (named in its README.md) decides its
  releases: adding versions/ or status/ files, or changing the corresponding
  author line, needs them as the author or an approval from them;
- rule changes (.github/, tools/, relay/, GOVERNANCE.md, AGENTS.md, README.md,
  the licences, datasets/README.md, and taking a name off datasets/restricted.txt or datasets/no-ai.txt) are
  voted on by contributors for 7 days and pass with at least 5 votes and more
  yes than no.
The repository owner and bots never vote. A vote is a pull request review:
"Approve" on the latest commit is a yes, and "Request changes" is a no.

This tool never checks out or runs a pull request's code. It reads the GitHub
API, sets a "Contributor vote" commit status, keeps one friendly comment up to
date on the pull request, grants the `infra` label once a rules vote passes (so
the checks allow rule files), and merges when the vote has passed and the
checks are green. Nothing a vote does can turn off the data guard: the checks
refuse data files whatever the labels.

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

from commons import DATASET_LISTS, RESTRICTED, restricted_list

API = "https://api.github.com"
CONTEXT = "Contributor vote"
MARKER = "<!-- contributor-vote -->"
REQUIRED_CHECKS = ("Folders, questions, pre-registrations, data and secrets", "Tool tests")
YES_WAIT = dt.timedelta(days=7)  # a first change or a new manuscript merges after this with no objection
RULES_WAIT = dt.timedelta(days=7)  # a rules vote stays open this long
RULES_VOTES = 5                    # and needs at least this many votes, with more yes than no
RULE_FILES = {"README.md", "AGENTS.md", "GOVERNANCE.md", "LICENSE", "LICENSES.md", "datasets/README.md"}
RULE_DIRS = (".github/", "tools/", "relay/")
WRITTEN = re.compile(r"^\s*Written by:\s*(AI|human|mixed)\b", re.I | re.M)
MANUSCRIPT = re.compile(r"^manuscripts/([^/]+)/(.*)$")
CORRESPONDING = re.compile(r"^Corresponding author:\s*(?P<name>[^<>\n]+?)\s*<(?P<email>[^<>@\s]+@[^<>@\s]+)>\s*"
                           r"\(@(?P<account>[A-Za-z0-9][A-Za-z0-9-]{0,38})\)\s*$", re.M)


def parse_time(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def is_bot(login, kind=""):
    return login.endswith("[bot]") or kind == "Bot"


# ---------- pure decisions (tested without GitHub) ----------

def is_rule_file(path):
    return path in RULE_FILES or path.startswith(RULE_DIRS)


def corresponding(readme_text):
    """The corresponding author's account from a manuscript's README.md, or ""."""
    m = CORRESPONDING.search(readme_text or "")
    return m.group("account") if m else ""


def requirements(files, author, restricted_removed=(), newcomer=False, new_manuscripts=(),
                 base_readmes=None, head_readmes=None):
    """What a pull request needs before it merges, from its changed files.

    files: [{"status", "filename"}]; restricted_removed: names this pull request takes off
    datasets/restricted.txt or datasets/no-ai.txt; newcomer: the author has nothing merged yet; new_manuscripts: manuscript
    folders this pull request starts; base_readmes / head_readmes: {manuscript: README.md text} before and
    after. Returns (requirements, why): a sorted list of ("rules", ""), ("yes", "") and ("author", <account>);
    an empty list means it merges once the checks pass.
    """
    base_readmes, head_readmes = base_readmes or {}, head_readmes or {}
    reqs, why = set(), []
    if newcomer:
        reqs.add(("yes", "")); why.append(f"this is {author}'s first change here")
    for name in sorted(new_manuscripts):
        reqs.add(("yes", "")); why.append(f"it starts a new manuscript, {name}")
    releases = set()
    for f in files:
        status, path = f.get("status", "modified"), f["filename"]
        m = MANUSCRIPT.match(path)
        if is_rule_file(path):
            reqs.add(("rules", "")); why.append(f"{path} is part of the rules or the machinery that runs them")
        elif path in DATASET_LISTS:
            if restricted_removed:
                reqs.add(("rules", "")); why.append(f"it takes {', '.join(sorted(restricted_removed))} off a "
                                                    "dataset list, which loosens a guard")
        elif path.startswith("datasets/"):
            reqs.add(("rules", "")); why.append(f"{path} sets what data may be shared")
        elif m and m.group(1) not in new_manuscripts:
            name, sub = m.groups()
            if status == "added" and sub.startswith(("versions/", "status/")):
                releases.add(name); why.append(f"{path} releases or records a version")
            elif sub == "README.md" and corresponding(base_readmes.get(name)) != corresponding(head_readmes.get(name)):
                releases.add(name); why.append(f"it changes {name}'s corresponding author")
    for name in sorted(releases):
        who = corresponding(base_readmes.get(name))
        if not who:
            reqs.add(("yes", "")); why.append(f"{name} names no corresponding author yet")
        elif who.lower() != author.lower():
            reqs.add(("author", who))
    return sorted(reqs), why


def votes(reviews, author, owner, head_sha):
    """(approvals, objections): each account's latest review, approvals counting only on the latest commit."""
    latest = {}
    for r in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        login = (r.get("user") or {}).get("login", "")
        if r.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[login] = r
    approvals, objections = set(), set()
    for login, r in latest.items():
        if login.lower() in (author.lower(), owner.lower()) or is_bot(login, (r.get("user") or {}).get("type", "")):
            continue
        if r["state"] == "APPROVED" and r.get("commit_id") == head_sha:
            approvals.add(login)
        elif r["state"] == "CHANGES_REQUESTED":
            objections.add(login)
    return approvals, objections


def hours(left):
    return int(left.total_seconds() // 3600) + 1


def tally(reqs, approvals, objections, contributors, author, owner, first_seen, now):
    """Whether every requirement is met, with a plain one-line reason."""
    voters = {c for c in contributors if c.lower() not in (author.lower(), owner.lower())}
    if not reqs:
        return {"level": "checks", "passed": True, "reason": "it merges as soon as the checks pass",
                "approvals": sorted(approvals), "objections": sorted(objections)}
    reasons, levels = [], []
    for kind, name in reqs:
        yes, no = approvals & voters, objections & voters
        if kind == "yes":
            levels.append("one yes")
            left = first_seen + YES_WAIT - now
            if yes:
                continue
            if no:
                reasons.append(f"it needs a yes from another contributor now that {', '.join(sorted(no))} asked "
                               "for changes")
            elif left > dt.timedelta(0):
                reasons.append(f"it needs a yes from another contributor, or {hours(left)} more hour(s) with "
                               "no objection")
        elif kind == "author":
            levels.append(f"corresponding author @{name}")
            if name.lower() not in {a.lower() for a in approvals}:
                reasons.append(f"releases are up to the corresponding author, @{name}: it merges once they approve it")
        elif kind == "rules":
            levels.append("rules vote")
            left = first_seen + RULES_WAIT - now
            tally_line = f"{len(yes)} yes and {len(no)} no so far"
            if len(yes) + len(no) < RULES_VOTES:
                reasons.append(f"a rule change needs at least {RULES_VOTES} votes from contributors ({tally_line})")
            elif len(yes) <= len(no):
                reasons.append(f"a rule change needs more yes than no ({tally_line})")
            if left > dt.timedelta(0):
                reasons.append(f"the vote stays open {hours(left)} more hour(s)")
    passed = not reasons
    reason = ("the vote passed (" + ", ".join(levels) + ")") if passed else "; ".join(reasons)
    return {"level": ", ".join(levels), "passed": passed, "reason": reason,
            "approvals": sorted(approvals), "objections": sorted(objections)}


def contributors_of(commits):
    """Accounts with at least one commit on main, bots left out."""
    out = set()
    for c in commits:
        login = (c.get("author") or {}).get("login")
        if login and not is_bot(login, (c.get("author") or {}).get("type", "")):
            out.add(login)
    return out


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
    if result["passed"]:
        lines = [MARKER, f"Thanks for this! The vote is settled: {result['reason']}, so it merges once the checks pass."]
    else:
        lines = [MARKER, f"Thanks for this! It's waiting because {result['reason']}."]
    if why:
        lines += ["", "Why: " + "; ".join(sorted(set(why))[:5]) + "."]
    lines += ["", f"How votes work is in [GOVERNANCE.md](https://github.com/{repo}/blob/main/GOVERNANCE.md): a review that "
              "approves the latest commit is a yes, and one that requests changes is a no. Anyone can comment "
              "`/revert` on a merged pull request to undo it. This note updates itself."]
    return "\n".join(lines)


def text_at(api, path, ref):
    try:
        raw = api.get(f"/repos/{{repo}}/contents/{urllib.parse.quote(path)}?ref={ref}")
        return base64.b64decode(raw["content"]).decode("utf-8", "replace")
    except (urllib.error.HTTPError, KeyError, TypeError):
        return None


def decide(api, number, now, dry=False, people_cache=None, out=print):
    pr = api.get(f"/repos/{{repo}}/pulls/{number}")
    if pr["state"] != "open":
        return None
    author, sha = pr["user"]["login"], pr["head"]["sha"]
    owner = api.repo.split("/")[0]
    labels = {l["name"] for l in pr.get("labels", [])}
    files = api.pages(f"/repos/{{repo}}/pulls/{number}/files")
    removed = set()
    for lst in DATASET_LISTS:
        if any(f["filename"] == lst for f in files):
            removed |= (restricted_list(text_at(api, lst, pr["base"]["sha"]) or "")
                        - restricted_list(text_at(api, lst, sha) or ""))
    if people_cache is None or "commits" not in people_cache:
        commits = api.pages("/repos/{repo}/commits?sha=" + (pr["base"]["ref"] or "main"))
        if people_cache is not None:
            people_cache["commits"] = commits
    else:
        commits = people_cache["commits"]
    contributors = contributors_of(commits)
    newcomer = author.lower() not in {c.lower() for c in contributors} and author.lower() != owner.lower()
    names = sorted({m.group(1) for m in (MANUSCRIPT.match(f["filename"]) for f in files) if m})
    base_readmes, head_readmes, new_manuscripts = {}, {}, set()
    for name in names:
        before = text_at(api, f"manuscripts/{name}/README.md", pr["base"]["sha"])
        if before is None:
            new_manuscripts.add(name)
            continue
        base_readmes[name] = before
        head_readmes[name] = text_at(api, f"manuscripts/{name}/README.md", sha) or ""
    reqs, why = requirements(files, author, removed, newcomer, new_manuscripts, base_readmes, head_readmes)
    reviews = api.pages(f"/repos/{{repo}}/pulls/{number}/reviews")
    comments = api.pages(f"/repos/{{repo}}/issues/{number}/comments")
    approvals, objections = votes(reviews, author, owner, sha)
    suites = api.get(f"/repos/{{repo}}/commits/{sha}/check-suites").get("check_suites", [])
    seen = [parse_time(s["created_at"]) for s in suites if s.get("created_at")]
    first_seen = max(min(seen) if seen else now, parse_time(pr["created_at"]))
    result = tally(reqs, approvals, objections, contributors, author, owner, first_seen, now)
    if pr.get("draft"):
        result.update(passed=False, reason="it's still a draft")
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
        if reqs or mine:
            if mine:
                if mine[-1]["body"] != text:
                    api.call("PATCH", mine[-1]["url"], {"body": text})
            else:
                api.call("POST", f"/repos/{{repo}}/issues/{number}/comments", {"body": text})
        if not result["passed"]:
            return result
        if any(k == "rules" for k, _ in reqs) and "infra" not in labels:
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
