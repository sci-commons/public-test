"""Tests for the contributor vote counter. Run: python3 -m unittest discover -s tools/tests"""
import base64
import datetime as dt
import pathlib
import sys
import unittest
import urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import governance as g  # noqa: E402

NOW = dt.datetime(2027, 6, 1, 12, tzinfo=dt.timezone.utc)
SHA = "a" * 40
BASE = "b" * 40
README = "# A title\n\nQuestion: P-0007\nCorresponding author: Ada Lovelace <ada@example.org> (@ada)\n"


def iso(t):
    return t.isoformat().replace("+00:00", "Z")


def commit(login, days_ago=30, kind="User"):
    return {"author": {"login": login, "type": kind},
            "commit": {"committer": {"date": iso(NOW - dt.timedelta(days=days_ago))}}}


def review(login, state, sha=SHA, minutes=0):
    return {"user": {"login": login}, "state": state, "commit_id": sha,
            "submitted_at": iso(NOW - dt.timedelta(minutes=60 - minutes))}


def comment(login, body, kind="User"):
    return {"user": {"login": login, "type": kind}, "body": body, "url": f"https://api/c/{login}",
            "created_at": iso(NOW - dt.timedelta(minutes=30))}


class FakeApi:
    """Answers the GitHub calls decide() makes from a small in-memory repository."""

    def __init__(self, files, author="ada", reviews=(), comments=(), labels=(), opened_hours=200,
                 contributors=("ada", "bo", "cy", "di", "ed", "fy", "gu"), checks="success", draft=False,
                 contents=None, base=None, head=None):
        self.repo = "sci-commons/sci-commons"
        self.calls = []
        opened = iso(NOW - dt.timedelta(hours=opened_hours))
        self.pr = {"state": "open", "user": {"login": author}, "head": {"sha": SHA},
                   "labels": [{"name": l} for l in labels], "created_at": opened, "draft": draft,
                   "base": {"ref": "main", "sha": BASE}, "title": "A change", "body": "Written by: human"}
        self.files = [{"status": f[0], "filename": f[1]} for f in files]
        self.reviews, self.comments = list(reviews), list(comments)
        self.commits = [commit(c) for c in contributors] + [commit("sci-commons", 300),
                                                             commit("github-actions[bot]", 1, "Bot")]
        self.checks = [{"name": n, "status": "completed", "conclusion": checks, "started_at": opened}
                       for n in g.REQUIRED_CHECKS]
        self.suites = [{"created_at": opened}]
        self.contents = contents or {}
        self.base = {"manuscripts/P-0007-x/README.md": README, **(base or {})}  # files on the base branch
        self.head = {**self.base, **(head or {})}

    def get(self, path):
        path = path.replace("{repo}", self.repo)
        if path.endswith("/pulls/1"):
            return self.pr
        if "/check-suites" in path:
            return {"check_suites": self.suites}
        if "/check-runs" in path:
            return {"check_runs": self.checks}
        if "/contents/" in path:
            name, ref = path.split("/contents/")[1].split("?ref=")
            name = name.replace("%2F", "/")
            if name.startswith("manuscripts/") or name in ("datasets/restricted.txt", "datasets/no-ai.txt"):
                text = (self.base if ref == BASE else self.head).get(name)
                if text is None:
                    raise urllib.error.HTTPError(path, 404, "Not Found", {}, None)
                return {"content": base64.b64encode(text.encode()).decode()}
            if isinstance(self.contents.get(name), list):  # a folder listing
                return [{"path": f"{name}/{n}"} for n in self.contents[name]]
            if name not in self.contents:
                raise urllib.error.HTTPError(path, 404, "Not Found", {}, None)
            return {"content": base64.b64encode(self.contents[name].encode()).decode()}
        if "/actions/workflows/checks.yml/runs" in path:
            return {"workflow_runs": [{"id": 77}]}
        raise KeyError(path)

    def pages(self, path, key=None, limit=30):
        if "/files" in path:
            return self.files
        if "/reviews" in path:
            return self.reviews
        if "/comments" in path:
            return self.comments
        if "/commits?" in path:
            return self.commits
        raise KeyError(path)

    def call(self, method, path, body=None):
        self.calls.append((method, path.replace("{repo}", self.repo), body))
        return {}

    def did(self, method, fragment):
        return any(m == method and fragment in p for m, p, _ in self.calls)


def run(api):
    return g.decide(api, 1, NOW, out=lambda *_: None)


def yes(*who):
    return [review(w, "APPROVED") for w in who]


class Requirements(unittest.TestCase):
    def test_most_changes_merge_on_the_checks(self):
        for path in ("projects/ada/x/a.py", "projects/bo/y/b.py", "priorities/new-q.md", "docs/pitfalls.md",
                     "manuscripts/P-0007-x/manuscript.md", "manuscripts/P-0007-x/reviews/human/r.md"):
            self.assertEqual(g.requirements([{"status": "modified", "filename": path}], "ada")[0], [], path)

    def test_rule_files_and_the_machinery_need_a_rules_vote(self):
        for path in ("README.md", "GOVERNANCE.md", "AGENTS.md", "LICENSE", ".github/workflows/x.yml",
                     "tools/build_manuscript.py", "relay/idea-box/worker.js", "datasets/README.md", "datasets/x/a.md"):
            self.assertEqual(g.requirements([{"status": "modified", "filename": path}], "ada")[0], [("rules", "")], path)

    def test_corresponding_author_line(self):
        self.assertEqual(g.corresponding(README), "ada")
        self.assertEqual(g.corresponding("Corresponding author: Ada <ada@example.org>\n"), "")


class Decisions(unittest.TestCase):
    def test_ordinary_change_merges_when_checks_pass(self):
        api = FakeApi([("modified", "manuscripts/P-0007-x/manuscript.md")], author="bo")
        self.assertTrue(run(api)["passed"])
        self.assertTrue(api.did("PUT", "/pulls/1/merge"))

    def test_nothing_merges_while_checks_fail(self):
        api = FakeApi([("added", "projects/ada/a.py")], checks="failure")
        run(api)
        self.assertFalse(api.did("PUT", "/pulls/1/merge"))

    def test_first_change_needs_one_yes_or_a_week_with_no_objection(self):
        files = [("added", "projects/zed/a.py")]
        self.assertFalse(run(FakeApi(files, author="zed", opened_hours=10))["passed"])
        self.assertTrue(run(FakeApi(files, author="zed", opened_hours=10, reviews=yes("bo")))["passed"])
        self.assertTrue(run(FakeApi(files, author="zed", opened_hours=170))["passed"])
        objected = run(FakeApi(files, author="zed", opened_hours=170, reviews=[review("bo", "CHANGES_REQUESTED")]))
        self.assertFalse(objected["passed"])
        self.assertIn("asked for changes", objected["reason"])

    def test_a_yes_from_someone_who_never_contributed_does_not_count(self):
        res = run(FakeApi([("added", "projects/zed/a.py")], author="zed", opened_hours=10, reviews=yes("stranger")))
        self.assertFalse(res["passed"])

    def test_starting_a_manuscript_needs_one_yes(self):
        files = [("added", "manuscripts/P-0009-new/README.md"), ("added", "manuscripts/P-0009-new/manuscript.md")]
        self.assertFalse(run(FakeApi(files, author="bo", opened_hours=10))["passed"])
        self.assertTrue(run(FakeApi(files, author="bo", opened_hours=10, reviews=yes("cy")))["passed"])
        self.assertTrue(run(FakeApi(files, author="bo", opened_hours=170))["passed"])

    def test_corresponding_author_releases_on_their_own_say(self):
        files = [("added", "manuscripts/P-0007-x/versions/v1.md")]
        self.assertTrue(run(FakeApi(files, author="ada"))["passed"])
        res = run(FakeApi(files, author="bo", reviews=yes("cy", "di")))
        self.assertFalse(res["passed"])
        self.assertIn("@ada", res["reason"])
        self.assertTrue(run(FakeApi(files, author="bo", reviews=yes("ada")))["passed"])

    def test_only_the_corresponding_author_hands_the_role_on(self):
        files = [("modified", "manuscripts/P-0007-x/README.md")]
        moved = {"manuscripts/P-0007-x/README.md": README.replace("Ada Lovelace <ada@example.org> (@ada)",
                                                                  "Bo <bo@example.org> (@bo)")}
        self.assertFalse(run(FakeApi(files, author="bo", head=moved))["passed"])
        self.assertTrue(run(FakeApi(files, author="ada", head=moved))["passed"])
        retitled = {"manuscripts/P-0007-x/README.md": README.replace("A title", "Another title")}
        self.assertTrue(run(FakeApi(files, author="bo", head=retitled))["passed"])

    def test_release_without_a_corresponding_author_needs_one_yes(self):
        base = {"manuscripts/P-0007-x/README.md": "# Old\n\nQuestion: P-0007\n"}
        files = [("added", "manuscripts/P-0007-x/versions/v1.md")]
        self.assertFalse(run(FakeApi(files, author="bo", base=base, opened_hours=10))["passed"])
        self.assertTrue(run(FakeApi(files, author="bo", base=base, opened_hours=10, reviews=yes("cy")))["passed"])

    def test_rule_change_needs_five_votes_more_yes_and_seven_days(self):
        files = [("modified", "GOVERNANCE.md")]
        self.assertFalse(run(FakeApi(files, reviews=yes("bo", "cy", "di", "ed")))["passed"])  # 4 votes
        five = yes("bo", "cy", "di", "ed", "fy")
        self.assertTrue(run(FakeApi(files, reviews=five, labels=["infra"]))["passed"])
        self.assertFalse(run(FakeApi(files, reviews=five, opened_hours=100))["passed"])  # under 7 days
        split = yes("bo", "cy", "di") + [review("ed", "CHANGES_REQUESTED"), review("fy", "CHANGES_REQUESTED"),
                                         review("gu", "CHANGES_REQUESTED")]
        res = run(FakeApi(files, reviews=split))
        self.assertFalse(res["passed"])
        self.assertIn("more yes than no", res["reason"])

    def test_author_owner_strangers_and_bots_do_not_vote(self):
        files = [("modified", "GOVERNANCE.md")]
        reviews = yes("ada", "sci-commons", "stranger", "bo", "cy", "di") + [
            {"user": {"login": "x[bot]", "type": "Bot"}, "state": "APPROVED", "commit_id": SHA, "submitted_at": iso(NOW)}]
        self.assertIn("3 yes", run(FakeApi(files, reviews=reviews))["reason"])

    def test_approval_on_an_older_commit_does_not_count(self):
        res = run(FakeApi([("added", "projects/zed/a.py")], author="zed", opened_hours=10,
                          reviews=[review("bo", "APPROVED", sha="c" * 40)]))
        self.assertFalse(res["passed"])

    def test_passed_rules_vote_grants_infra_and_reruns_checks_before_merging(self):
        api = FakeApi([("modified", "tools/build_priorities.py")], reviews=yes("bo", "cy", "di", "ed", "fy"))
        run(api)
        granted = [b for m, p, b in api.calls if p.endswith("/issues/1/labels")]
        self.assertEqual(granted, [{"labels": ["infra"]}])
        self.assertFalse(api.did("PUT", "/pulls/1/merge"))

    def test_adding_a_restricted_name_merges_but_removing_one_is_a_rule_change(self):
        files = [("modified", "datasets/restricted.txt")]
        base = {"datasets/restricted.txt": "ADNI\nABCD\n"}
        self.assertTrue(run(FakeApi(files, base=base, head={"datasets/restricted.txt": "ADNI\nABCD\nHRS\n"}))["passed"])
        res = run(FakeApi(files, base=base, head={"datasets/restricted.txt": "ADNI\n"}))
        self.assertFalse(res["passed"])
        self.assertIn("rule change", res["reason"])

    def test_removing_a_no_ai_name_is_a_rule_change(self):
        files = [("modified", "datasets/no-ai.txt")]
        base = {"datasets/no-ai.txt": "HRS\nSHARE\n"}
        self.assertTrue(run(FakeApi(files, base=base, head={"datasets/no-ai.txt": "HRS\nSHARE\nELSA\n"}))["passed"])
        res = run(FakeApi(files, base=base, head={"datasets/no-ai.txt": "HRS\n"}))
        self.assertFalse(res["passed"])
        self.assertIn("rule change", res["reason"])

    def test_draft_never_merges(self):
        self.assertFalse(run(FakeApi([("added", "projects/ada/a.py")], draft=True))["passed"])

    def test_one_friendly_comment_kept_up_to_date(self):
        mine = comment("github-actions[bot]", g.MARKER + "\nold", kind="Bot")
        api = FakeApi([("modified", "GOVERNANCE.md")], comments=[mine])
        run(api)
        self.assertTrue(api.did("PATCH", mine["url"]))
        self.assertFalse(api.did("POST", "/issues/1/comments"))
        text = [b for m, p, b in api.calls if m == "PATCH"][0]["body"]
        self.assertTrue(text.split("\n")[1].startswith("Thanks for this!"))


if __name__ == "__main__":
    unittest.main()
