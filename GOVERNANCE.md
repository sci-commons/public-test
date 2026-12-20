# Governance

Contributors decide everything here. No person or account leads, owns or can override the work. The `tools/governance.py` action counts votes on every open pull request, shows the result as a **Contributor vote** status and in one comment it keeps up to date, and merges the pull request when the vote and the checks have both passed.

## Who votes

An **eligible contributor** has a GitHub account at least 180 days old and a contribution merged into `main` at least 14 days ago. The repository owner's account and bots never vote. An **active contributor** is eligible and has had something merged in the last 180 days. A person is **signed on** to a manuscript once their `manuscripts/<name>/people/<account>.md` is merged, and their sign-on counts while they have had an edit to that manuscript merged in the last six months (joining counts as one). An idle sign-on counts again after their next merged edit, so a crowd of idle or hostile sign-ups can't hold a manuscript up.

You vote with a pull request review: **Approve** counts for the latest commit only, so a new push asks for new approvals. **Request changes** is an objection. Anyone with a merged contribution can comment `/hold` followed by a reason, such as `/hold the second table has the wrong sample size`, to stop a merge, and `/unhold` lifts their own hold. A hold with no reason doesn't count. A hold lapses 14 days after that person first put it on the pull request, unless a second person backs it by putting their own hold on it (for a manuscript, someone signed on), so one person can pause a change to raise a problem but can't block it forever. A hold from an eligible contributor counts as an objection. A pull request author's own approval never counts, so nobody can release a version or make a big change alone: if the author is the only person signed on, it waits until someone else signs on and approves.

## What each change needs

| Change | Who decides | Approvals | Wait (from the latest commit) |
|---|---|---|---|
| Your own `projects/<you>/` folder, a new question, new review or note files, small manuscript edits | nobody: the checks | none | none |
| Shared tooling, `.github/`, the website, other people's folders | eligible contributors | 2 (or every eligible contributor, if fewer) | 72 hours |
| A big manuscript change: any line under the abstract, summary or conclusions headings of `manuscript.md` removed or changed, or the file removed or renamed | people signed on | 2 (or all of them, if fewer), and more yes than no | 72 hours |
| A manuscript version (`versions/vN.md`, in a pull request of its own) | people signed on, counting only those who vote | at least 1, and more yes than no | 7 days, and no open `/hold` |
| The rules: this file, `AGENTS.md`, `README.md`, the licences, the checks and the vote counter, and a `public` dataset note or one that loosens its `ai_tools` rule | active contributors | a majority | 7 days |

For shared files and the rules, objections must be outvoted: approvals have to be at least twice the objections. For big manuscript changes and versions, approvals have to outnumber objections among the people signed on who vote; silence counts for nothing. A `/hold` on an ordinary pull request turns it into one that needs a vote. A passed vote on shared files adds the `infra` label, so the checks allow them. A Preprint or Published badge can only go on a released version, so the text the commons posts or publishes is always one that the people signed on voted to release.

## Authorship

No vote, sign-on, review or rule here makes anyone an author. The people involved in a manuscript negotiate authorship among themselves under the venue's rules, and it reflects only human contribution. An AI is not a person: an agent is never an author, and a fully AI-written manuscript has no authors. Most journals require human authors, so such a manuscript stays on the website unless people add substantial work of their own.

## What no vote can change

- The data guard. The repository never holds data: the checks refuse data files, per-person tables, binaries and numbers next to a restricted dataset's name whatever the labels, so no vote can let data in.
- The dataset notes' history. Notes in `datasets/` are only ever added; none can be edited or deleted.
- Anyone's own data terms and licences (`LICENSES.md`).

## The owner account

GitHub requires one owner account. It never votes and never merges. It acts only to take down content that breaks a dataset's terms or the law, to recover from a compromised account, or to apply a settings change that contributors voted for in a pull request. If its password is retired, none of these can happen, so every rule above has to hold on its own.

## Known limits

- New communities have few eligible voters: until two accounts qualify, anything that needs a vote waits.
- Many old accounts could still coordinate a vote. The 14-day wait after a first contribution and the 72-hour and 7-day windows give everyone time to object.
- GitHub may ask someone with write access to approve the checks of a first-time contributor's pull request. The fork setting in `.github/SETUP.md` keeps that to brand-new GitHub accounts.
