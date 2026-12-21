# Governance

We trust people. Most changes merge as soon as the checks pass, the checks only catch mistakes, and anyone can undo a merged change. No person or account leads, owns or can override the work. The `tools/governance.py` action reads every open pull request, shows what it still needs as a **Contributor vote** status and in one friendly note it keeps up to date, and merges it once that and the checks are done.

## Who's who

- **Contributor:** any GitHub account with at least one change merged into `main`. The repository owner's account and bots never vote.
- **Corresponding author:** whoever starts a manuscript. Their `README.md` names them as `Corresponding author: Name <email> (@account)`, both public. They decide its releases and its co-authors, and answer only for versions they post as preprints or publish, not drafts or other releases.

A vote is a pull request review: **Approve** on the latest commit is a yes (a new push asks again), and **Request changes** is a no or an objection. Your own review on your own pull request doesn't count.

## The rules

1. **Everything else merges once the checks pass.** Your own work, other people's folders, questions, reviews, notes, the website's pages and any edit to a manuscript's text.
2. **One yes.** Your very first change to the repository, and starting a new manuscript, each need a yes from one contributor other than you, or 7 days with no objection.
3. **The corresponding author decides releases.** Releasing a version (`versions/vN.md`), recording a preprint or publication (`status/`), and changing the corresponding author line all need the corresponding author: they open the pull request or approve it. If a manuscript names no corresponding author, these need one yes instead.
4. **Rule changes take a vote.** Changes to `.github/` (workflows, templates, settings notes), `tools/` (the checks, the vote counter and the other actions), `relay/`, this file, `README.md`, `AGENTS.md`, the licences, `datasets/README.md`, and taking a name off either dataset list, `datasets/restricted.txt` or `datasets/no-ai.txt` (adding one merges once the checks pass). Contributors vote for 7 days, and the change passes with at least 5 votes and more yes than no. A passed vote adds the `infra` label, so the checks allow the files.
5. **Anyone can undo.** Comment `/revert` on any merged pull request. A branch that undoes it appears, with a link that opens the undo as a pull request, and it goes through these same rules.

## Authorship

Authorship is optional; research is its own reward. No vote, review or rule here makes anyone an author. The corresponding author decides co-authorship based on contributions, judged by CRediT roles, after posting the proposed list for a week in the manuscript's discussion ([Deciding authors](manuscripts/README.md#deciding-authors)). Contributors who aren't authors are acknowledged by name. An AI is not a person: an agent is never an author, and a fully AI-written manuscript has no authors. Most journals require human authors, so such a manuscript stays on the website unless people add substantial work of their own.

## What no vote can change

- The data guard. The repository never holds data: the checks refuse data files, per-person tables, binaries and numbers next to a restricted dataset's name whatever the labels, so no vote can let data in.
- The secrets check, and the checks running `main`'s own copy of the rules, so a pull request can't change the rules it is judged by.
- A pull request that takes a name off a dataset list is still checked against it, so nothing can slip in while the name comes off.
- The no-AI guard: an AI-written pull request may not add code that names a dataset on `datasets/no-ai.txt`, whatever the labels.
- Anyone's own data terms and licences (`LICENSES.md`).

## The owner account

GitHub requires one owner account. It never votes and never merges. It acts only to take down content that breaks a dataset's terms or the law, to recover from a compromised account, or to apply a settings change that contributors voted for in a pull request. If its password is retired, none of these can happen, so every rule above has to hold on its own.

## Known limits

- Until 5 contributors other than the author vote, no rule change can pass.
- Any account with one merged change can vote, so several accounts run by one person could carry a rules vote. The 7-day window gives everyone time to vote no, and anyone can `/revert`.
- If a corresponding author disappears, nobody can release that manuscript; a group can start another manuscript on the same question.
- GitHub may ask someone with write access to approve the checks of a first-time contributor's pull request. The fork setting in `.github/SETUP.md` keeps that to brand-new GitHub accounts.
