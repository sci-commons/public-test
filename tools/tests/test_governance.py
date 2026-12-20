"""Tests for the contributor vote counter. Run: python3 -m unittest discover -s tools/tests"""
import base64
import urllib.error
import datetime as dt
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import governance as g

NOW = dt.datetime(2027, 6, 1, 12, tzinfo=dt.timezone.utc)
OLD = NOW - dt.timedelta(days=400)
SHA = "a" * 40


def iso(t):
    return t.isoformat().replace("+00:00", "Z")


def commit(login, days_ago, kind="User"):
    return {"author": {"login": login, "type": kind},
            "commit": {"committer": {"date": iso(NOW - dt.timedelta(days=days_ago))}}}


def review(login, state, sha=SHA, minutes=0):
    return {"user": {"login": login}, "state": state, "commit_id": sha,
            "submitted_at": iso(NOW - dt.timedelta(minutes=60 - minutes))}


def comment(login, body, minutes=0, kind="User"):
    return {"user": {"login": login, "type": kind}, "body": body, "url": f"https://api/c/{login}{minutes}",
            "created_at": iso(NOW - dt.timedelta(minutes=60 - minutes))}


class FakeApi:
    """Answers the GitHub calls decide() makes from a small in-memory repository."""

    def __init__(self, files, author="ada", reviews=(), comments=(), labels=(), opened_hours=200,
                 commits=None, accounts=None, checks="success", draft=False, contents=None, people=None, body="",
                 idle=()):
        self.repo = "sci-commons/sci-commons"
        self.calls = []
        opened = iso(NOW - dt.timedelta(hours=opened_hours))
        self.pr = {"state": "open", "user": {"login": author}, "head": {"sha": SHA},
                   "labels": [{"name": l} for l in labels], "created_at": opened, "draft": draft, "base": {"ref": "main", "sha": "b" * 40},
                   "title": "A change", "body": body}
        self.files = [{"status": f[0], "filename": f[1], "additions": f[2] if len(f) > 2 else 1,
                       "deletions": f[3] if len(f) > 3 else 0, "patch": f[4] if len(f) > 4 else ""} for f in files]
        self.people = people or {}
        self.idle = set(idle)  # signed-on accounts with no edit to the manuscript in six months
        self.reviews, self.comments = list(reviews), list(comments)
        self.commits = commits if commits is not None else [
            commit("bo", 30), commit("cy", 30), commit("di", 30), commit("ada", 30), commit("sci-commons", 300),
            commit("github-actions[bot]", 1, "Bot")]
        self.accounts = accounts or {"bo": OLD, "cy": OLD, "di": OLD, "ada": OLD, "sci-commons": OLD,
                                     "newbie": NOW - dt.timedelta(days=3)}
        self.checks = [{"name": n, "status": "completed", "conclusion": checks, "started_at": opened}
                       for n in g.REQUIRED_CHECKS]
        self.suites = [{"created_at": opened}]
        self.contents = contents or {}

    def get(self, path):
        path = path.replace("{repo}", self.repo)
        if path.endswith("/pulls/1"):
            return self.pr
        if "/check-suites" in path:
            return {"check_suites": self.suites}
        if "/check-runs" in path:
            return {"check_runs": self.checks}
        if path.startswith("/users/"):
            return {"created_at": iso(self.accounts[path.split("/")[2]])}
        if "/people?ref=" in path:
            name = path.split("/manuscripts/")[1].split("/")[0]
            return [{"name": f"{login}.md"} for login in self.people.get(name, [])]
        if "/contents/" in path and "manuscript.md" in path:
            return {"content": base64.b64encode(self.contents.get("base", "").encode()).decode()}
        if "/contents/" in path:
            name = path.split("/contents/")[1].split("?")[0].replace("%2F", "/")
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
        if "/commits?" in path and "&path=manuscripts/" in path:
            name = path.split("&path=manuscripts/")[1].split("&")[0]
            return [commit(l, 30) for l in self.people.get(name, []) if l not in self.idle]
        if "/commits?" in path:
            return self.commits
        raise KeyError(path)

    def call(self, method, path, body=None):
        self.calls.append((method, path.replace("{repo}", self.repo), body))
        return {}

    def did(self, method, fragment):
        return any(m == method and fragment in p for m, p, _ in self.calls)

    def status(self):
        return [b for m, p, b in self.calls if "/statuses/" in p][-1]


def run(api):
    return g.decide(api, 1, NOW, out=lambda *_: None)


class LevelTests(unittest.TestCase):
    def test_own_folder_question_and_manuscript_files_are_ordinary(self):
        files = [("added", "projects/ada/x/a.py"), ("added", "priorities/new-q.md"), ("added", "manuscripts/P-0001-x/ai/drafts/002-v.md")]
        self.assertEqual(g.level_of(files, "ada")[0], "ordinary")

    def test_dataset_note_that_loosens_ai_rules_needs_a_rules_vote(self):
        old = "---\naccess: restricted\nai_tools: barred\n---\n"
        new = "---\naccess: restricted\nai_tools: allowed\n---\n"
        contents = {"datasets/lbcc": ["2026-01-01.md"], "datasets/lbcc/2026-01-01.md": old,
                    "datasets/lbcc/2026-02-01.md": new}
        res = run(FakeApi([("added", "datasets/lbcc/2026-02-01.md")], contents=contents))
        self.assertFalse(res["passed"])
        contents["datasets/lbcc/2026-02-01.md"] = old.replace("2026", "")
        res = run(FakeApi([("added", "datasets/lbcc/2026-02-01.md")], contents=contents))
        self.assertTrue(res["passed"])

    def test_data_tooling_and_other_folders_are_guarded(self):
        for path in ("data/rbc/x/t.tsv", "tools/build_priorities.py",
                     ".github/workflows/maintain.yml", "docs/index.html", "projects/bo/a.md"):
            self.assertEqual(g.level_of([("modified", path)], "ada")[0], "guarded", path)

    def test_a_summary_table_in_your_own_folder_is_ordinary(self):
        # Data files are refused by the checks themselves, so no vote is involved.
        self.assertEqual(g.level_of([("added", "projects/ada/x/table.csv")], "ada")[0], "ordinary")

    def test_rules_files_and_datasets_are_rules(self):
        for path in ("GOVERNANCE.md", "AGENTS.md", "README.md", "LICENSE", "tools/governance.py",
                     "tools/check_pr.py", ".github/workflows/automerge.yml", "datasets/abcd/2026-01-01.md"):
            self.assertEqual(g.level_of([("modified", path)], "ada")[0], "rules", path)

    def test_new_restricted_dataset_is_ordinary_but_new_public_one_is_rules(self):
        files = [("added", "datasets/newset/2026-01-01.md")]
        self.assertEqual(g.level_of(files, "ada", {"datasets/newset/2026-01-01.md": "restricted"})[0], "ordinary")
        self.assertEqual(g.level_of(files, "ada", {"datasets/newset/2026-01-01.md": "public"})[0], "rules")


class PeopleTests(unittest.TestCase):
    def test_eligibility_needs_old_account_and_two_week_old_commit(self):
        commits = [commit("old", 20), commit("recent", 5), commit("young", 20), commit("sci-commons", 300),
                   commit("github-actions[bot]", 30, "Bot")]
        accounts = {"old": OLD, "recent": OLD, "young": NOW - dt.timedelta(days=60), "sci-commons": OLD}
        contributors, eligible, active = g.people(commits, accounts, NOW, "sci-commons")
        self.assertEqual(eligible, {"old"})
        self.assertIn("young", contributors)
        self.assertNotIn("github-actions[bot]", contributors)
        self.assertNotIn("sci-commons", eligible)  # the owner never votes

    def test_active_means_a_commit_in_the_last_180_days(self):
        commits = [commit("a", 400), commit("b", 400), commit("b", 10)]
        _, eligible, active = g.people(commits, {"a": OLD, "b": OLD}, NOW, "o")
        self.assertEqual(eligible, {"a", "b"})
        self.assertEqual(active, {"b"})


class DecideTests(unittest.TestCase):
    def test_ordinary_pull_request_merges_when_checks_pass(self):
        api = FakeApi([("added", "projects/ada/x/a.py")])
        self.assertTrue(run(api)["passed"])
        self.assertTrue(api.did("PUT", "/pulls/1/merge"))
        self.assertEqual(api.status()["state"], "success")

    def test_nothing_merges_while_checks_fail(self):
        api = FakeApi([("added", "projects/ada/x/a.py")], checks="failure")
        run(api)
        self.assertFalse(api.did("PUT", "/pulls/1/merge"))

    def test_data_needs_two_approvals_and_72_hours(self):
        files = [("added", "data/rbc/x/t.tsv")]
        api = FakeApi(files, reviews=[review("bo", "APPROVED")])
        self.assertFalse(run(api)["passed"])
        self.assertFalse(api.did("PUT", "/merge"))
        self.assertEqual(api.status()["state"], "pending")
        api = FakeApi(files, reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")], opened_hours=10)
        self.assertIn("hour", run(api)["reason"])
        api = FakeApi(files, reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")], labels=["infra"])
        self.assertTrue(run(api)["passed"])
        self.assertTrue(api.did("PUT", "/pulls/1/merge"))

    def test_passed_vote_grants_infra_and_reruns_checks_before_merging(self):
        api = FakeApi([("modified", "tools/build_priorities.py")],
                      reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")])
        self.assertTrue(run(api)["passed"])
        self.assertTrue(api.did("POST", "/issues/1/labels"))
        self.assertTrue(api.did("POST", "/actions/runs/77/rerun"))
        self.assertFalse(api.did("PUT", "/merge"))

    def test_approval_on_an_older_commit_does_not_count(self):
        api = FakeApi([("added", "data/rbc/x/t.tsv")], labels=["infra"],
                      reviews=[review("bo", "APPROVED", sha="b" * 40), review("cy", "APPROVED")])
        self.assertFalse(run(api)["passed"])

    def test_author_owner_and_new_accounts_cannot_approve(self):
        commits = [commit("ada", 30), commit("sci-commons", 300), commit("newbie", 30), commit("bo", 30)]
        api = FakeApi([("added", "data/rbc/x/t.tsv")], labels=["infra"], commits=commits,
                      reviews=[review("ada", "APPROVED"), review("sci-commons", "APPROVED"),
                               review("newbie", "APPROVED"), review("bo", "APPROVED")])
        res = run(api)
        self.assertEqual(res["approvals"], ["bo"])
        self.assertTrue(res["passed"])  # bo is the only eligible voter besides the author, so one approval is the bar

    def test_hold_stops_an_ordinary_merge_until_a_vote_clears_it(self):
        files = [("added", "projects/ada/x/a.py")]
        api = FakeApi(files, comments=[comment("bo", "/hold please wait")])
        res = run(api)
        self.assertFalse(res["passed"])
        self.assertEqual(res["level"], "guarded")
        self.assertFalse(api.did("PUT", "/merge"))
        api = FakeApi(files, comments=[comment("bo", "/hold the numbers look off"), comment("bo", "/unhold", minutes=5)])
        self.assertTrue(run(api)["passed"])
        api = FakeApi(files, labels=["infra"], comments=[comment("bo", "/hold the numbers look off")],
                      reviews=[review("cy", "APPROVED"), review("di", "APPROVED")])
        self.assertTrue(run(api)["passed"])  # two approvals outvote one hold

    def test_hold_without_a_reason_does_not_count(self):
        api = FakeApi([("added", "projects/ada/x/a.py")], comments=[comment("bo", "/hold")])
        self.assertTrue(run(api)["passed"])

    def test_lone_hold_lapses_after_fourteen_days(self):
        old = comment("bo", "/hold the numbers look off")
        old["created_at"] = iso(NOW - dt.timedelta(days=15))
        self.assertTrue(run(FakeApi([("added", "projects/ada/x/a.py")], comments=[old]))["passed"])
        fresh = comment("bo", "/hold the numbers look off")
        fresh["created_at"] = iso(NOW - dt.timedelta(days=13))
        self.assertFalse(run(FakeApi([("added", "projects/ada/x/a.py")], comments=[fresh]))["passed"])

    def test_renewing_a_hold_does_not_restart_the_clock(self):
        first = comment("bo", "/hold the numbers look off")
        first["created_at"] = iso(NOW - dt.timedelta(days=20))
        again = comment("bo", "/hold still off")
        again["created_at"] = iso(NOW - dt.timedelta(days=1))
        self.assertTrue(run(FakeApi([("added", "projects/ada/x/a.py")], comments=[first, again]))["passed"])

    def test_backed_hold_does_not_lapse(self):
        bo = comment("bo", "/hold the numbers look off")
        bo["created_at"] = iso(NOW - dt.timedelta(days=30))
        cy = comment("cy", "/hold agreed, table 2 is wrong")
        cy["created_at"] = iso(NOW - dt.timedelta(days=29))
        api = FakeApi([("added", "projects/ada/x/a.py")], comments=[bo, cy])
        self.assertFalse(run(api)["passed"])

    def test_hold_from_someone_who_never_contributed_is_ignored(self):
        api = FakeApi([("added", "projects/ada/x/a.py")], comments=[comment("stranger", "/hold this is wrong")])
        self.assertTrue(run(api)["passed"])

    def test_objection_needs_twice_the_approvals(self):
        api = FakeApi([("added", "data/rbc/x/t.tsv")], labels=["infra"],
                      reviews=[review("bo", "APPROVED"), review("cy", "APPROVED"), review("di", "CHANGES_REQUESTED")])
        self.assertTrue(run(api)["passed"])
        api = FakeApi([("added", "data/rbc/x/t.tsv")], labels=["infra"], commits=[
            commit(x, 30) for x in ("ada", "bo", "cy", "di", "ed")], accounts={x: OLD for x in ("ada", "bo", "cy", "di", "ed")},
            reviews=[review("bo", "APPROVED"), review("cy", "APPROVED"), review("di", "CHANGES_REQUESTED"),
                     review("ed", "CHANGES_REQUESTED")])
        self.assertFalse(run(api)["passed"])

    def test_rule_change_needs_a_majority_and_seven_days(self):
        voters = ("ada", "bo", "cy", "di", "ed", "fi")
        base = dict(commits=[commit(x, 30) for x in voters], accounts={x: OLD for x in voters}, labels=["infra"])
        api = FakeApi([("modified", "GOVERNANCE.md")], reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")], **base)
        self.assertFalse(run(api)["passed"])  # 2 of 3 needed (5 active besides the author)
        three = [review("bo", "APPROVED"), review("cy", "APPROVED"), review("di", "APPROVED")]
        api = FakeApi([("modified", "GOVERNANCE.md")], reviews=three, opened_hours=100, **base)
        self.assertFalse(run(api)["passed"])  # 7 days not over
        api = FakeApi([("modified", "GOVERNANCE.md")], reviews=three, opened_hours=170, **base)
        self.assertTrue(run(api)["passed"])

    def test_fake_accounts_cannot_carry_a_vote(self):
        fakes = [f"sock{i}" for i in range(10)]
        commits = [commit("ada", 30)] + [commit(f, 20) for f in fakes]
        accounts = {"ada": OLD, **{f: NOW - dt.timedelta(days=30) for f in fakes}}
        api = FakeApi([("modified", "tools/check_pr.py")], commits=commits, accounts=accounts, labels=["infra"],
                      reviews=[review(f, "APPROVED") for f in fakes], opened_hours=500)
        res = run(api)
        self.assertFalse(res["passed"])
        self.assertIn("no eligible", res["reason"])

    def test_small_manuscript_edit_merges_and_records_who_wrote_it(self):
        api = FakeApi([("modified", "manuscripts/P-0007-scanner/manuscript.md", 3, 2)],
                      body="Fixes a typo.\n\nWritten by: human")
        self.assertTrue(run(api)["passed"])
        merge = [b for m, p, b in api.calls if p.endswith("/merge")][0]
        self.assertEqual(merge["commit_message"], "Written-by: human")

    def test_big_manuscript_change_needs_two_signed_on_approvals(self):
        files = [("removed", "manuscripts/P-0007-scanner/manuscript.md")]
        people = {"P-0007-scanner": ["ada", "bo", "cy"]}
        api = FakeApi(files, people=people, reviews=[review("bo", "APPROVED"), review("di", "APPROVED")])
        res = run(api)
        self.assertFalse(res["passed"])  # di approved but never signed on
        self.assertIn("people signed on", res["reason"])
        api = FakeApi(files, people=people, reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")])
        self.assertTrue(run(api)["passed"])
        self.assertFalse(api.did("POST", "/issues/1/labels"))  # manuscript votes need no infra label

    def test_editing_the_conclusions_is_big(self):
        base = "# Methods\nWe did it.\n# Conclusions\nIt works.\n"
        path = "manuscripts/P-0007-x/manuscript.md"
        change = lambda patch: [{"status": "modified", "filename": path, "additions": 1, "deletions": 1, "patch": patch}]
        reqs, _ = g.requirements(change("@@ -4 +4 @@\n-It works.\n+It mostly works."), "ada", base_texts={path: base})
        self.assertEqual(reqs, [("big", "P-0007-x")])
        reqs, _ = g.requirements(change("@@ -2 +2 @@\n-We did it.\n+We did it twice."), "ada", base_texts={path: base})
        self.assertEqual(reqs, [])
        long = [{"status": "modified", "filename": path, "additions": 60, "deletions": 50,
                 "patch": "@@ -2 +2 @@\n-We did it.\n+We did it twice."}]
        self.assertEqual(g.requirements(long, "ada", base_texts={path: base})[0], [])  # length alone is no vote

    def test_version_counts_only_those_who_vote(self):
        files = [("added", "manuscripts/P-0007-scanner/versions/v1.md")]
        people = {"P-0007-scanner": ["ada", "bo", "cy", "di"]}
        one = [review("bo", "APPROVED")]  # cy and di stay silent: no longer a block
        self.assertTrue(run(FakeApi(files, people=people, reviews=one, opened_hours=170))["passed"])
        tie = [review("bo", "APPROVED"), review("cy", "CHANGES_REQUESTED")]
        res = run(FakeApi(files, people=people, reviews=tie, opened_hours=170))
        self.assertFalse(res["passed"])
        self.assertIn("more approvals than objections", res["reason"])
        two = tie + [review("di", "APPROVED")]
        self.assertTrue(run(FakeApi(files, people=people, reviews=two, opened_hours=170))["passed"])

    def test_idle_sign_ons_stop_counting(self):
        files = [("added", "manuscripts/P-0007-scanner/versions/v1.md")]
        people = {"P-0007-scanner": ["ada", "bo", "cy"]}
        # cy signed on but has had nothing merged on this manuscript in six months: cy's no doesn't count
        reviews = [review("bo", "APPROVED"), review("cy", "CHANGES_REQUESTED")]
        self.assertTrue(run(FakeApi(files, people=people, reviews=reviews, opened_hours=170, idle={"cy"}))["passed"])
        # only idle people besides the author: nobody can vote, so it waits
        res = run(FakeApi(files, people=people, reviews=[review("bo", "APPROVED")], opened_hours=170,
                          idle={"bo", "cy"}))
        self.assertFalse(res["passed"])
        self.assertEqual(g.active_sign_ons({"Ada", "bo"}, [commit("ada", 3)]), {"Ada"})

    def test_no_solo_release_or_big_change(self):
        people = {"P-0007-scanner": ["ada"]}  # the author is the only person signed on
        for files in ([("added", "manuscripts/P-0007-scanner/versions/v1.md")],
                      [("removed", "manuscripts/P-0007-scanner/manuscript.md")]):
            res = run(FakeApi(files, people=people, reviews=[review("ada", "APPROVED")]))
            self.assertFalse(res["passed"])
            self.assertIn("no eligible people signed on", res["reason"])
        people = {"P-0007-scanner": ["ada", "bo"]}
        res = run(FakeApi([("added", "manuscripts/P-0007-scanner/versions/v1.md")], people=people,
                          reviews=[review("ada", "APPROVED"), review("bo", "APPROVED")]))
        self.assertTrue(res["passed"])

    def test_version_needs_a_signed_on_yes_seven_days_and_no_hold(self):
        files = [("added", "manuscripts/P-0007-scanner/versions/v1.md")]
        people = {"P-0007-scanner": ["ada", "bo", "cy", "di"]}
        two = [review("bo", "APPROVED"), review("cy", "APPROVED")]
        self.assertTrue(run(FakeApi(files, people=people, reviews=two, opened_hours=170))["passed"])
        self.assertFalse(run(FakeApi(files, people=people, reviews=two, opened_hours=100))["passed"])
        self.assertFalse(run(FakeApi(files, people=people, reviews=[], opened_hours=170))["passed"])
        held = FakeApi(files, people=people, reviews=two + [review("di", "APPROVED")], opened_hours=170,
                       comments=[comment("bo", "/hold the numbers look off")])
        self.assertIn("no open /hold", run(held)["reason"])

    def test_draft_and_hold_label_never_merge(self):
        self.assertFalse(run(FakeApi([("added", "projects/ada/a.py")], draft=True))["passed"])
        self.assertFalse(run(FakeApi([("added", "projects/ada/a.py")], labels=["hold"]))["passed"])

    def test_one_comment_kept_up_to_date(self):
        mine = comment("github-actions[bot]", g.MARKER + "\nold", kind="Bot")
        api = FakeApi([("added", "data/rbc/x/t.tsv")], comments=[mine])
        run(api)
        self.assertTrue(api.did("PATCH", mine["url"]))
        self.assertFalse(api.did("POST", "/issues/1/comments"))

    def test_vote_never_grants_data_reviewed(self):
        api = FakeApi([("modified", "tools/build_priorities.py")],
                      reviews=[review("bo", "APPROVED"), review("cy", "APPROVED")])
        run(api)
        granted = [b for m, p, b in api.calls if p.endswith("/issues/1/labels")]
        self.assertEqual(granted, [{"labels": ["infra"]}])


if __name__ == "__main__":
    unittest.main()
