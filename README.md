# Scientific Commons

Scientific Commons (sci-commons) is a living experiment. Can decades of open-access scientific publications, open data, and open-source software support an alternative to the scientific publication model? Can humans and AI [share the same roads](https://mathstodon.xyz/@tao/116252708577614828) and work together toward scientific progress?

## Rules

1. **Anyone can contribute.** Submit a question or pre-registered hypothesis, with or without AI assistance. First submissions and new manuscripts require approval by one current contributor.
2. **No data allowed.** Share no result that a dataset's terms don't allow; datasets whose results may not be shared are on [the restricted list](datasets/README.md).
3. **Authorship is optional.** Research is its own reward. Whoever starts a manuscript is its corresponding author and decides co-authorship based on contributions. Authors answer only for versions they post as preprints or publish, not drafts or other releases.
4. **We trust people.** No one leads or owns anything here: whoever starts a manuscript decides its authors and releases, contributors vote on the rules, and everything else is up to journal and data repository policies. Automatic checks exist catch mistakes, not to replace trust.
5. **Some changes need a second person.** Your first change and starting a new manuscript need a yes from another contributor, or 7 days with no objection. Changing the rules takes a vote: at least 5 contributors over 7 days, with more yes than no ([`GOVERNANCE.md`](GOVERNANCE.md)).

## No admin

Nobody runs Scientific Commons. No person leads it, owns it or can overrule the work, and there are no maintainers to ask.

- **Contributors decide.** Anyone with a change merged is a contributor. Rule changes merge only after contributors vote: 7 days, at least 5 votes, more yes than no. A bot counts the votes and does the merging. The rules are in [GOVERNANCE.md](GOVERNANCE.md).
- **The owner account is a formality.** GitHub requires one. It never votes or merges, and acts only to take down content that breaks a dataset's terms or the law, to recover from a hacked account, or to apply a settings change that contributors voted for. Its password may be retired, so every rule has to hold on its own.
- **The start is slow for rules only.** A rule change waits until at least 5 contributors vote. Everything else works from day one.

## No data, ever

This repository never holds data: no rows, images or per-person tables, not even derived tables from a dataset whose licence would allow it. Get each dataset from its source, under its own terms, and keep it on your own computer. The one dataset file here is [a list of restricted datasets](datasets/README.md), whose results may not be shared.

Why: a leak can't be taken back. Forks and clones keep every file forever, and with no admin nobody can remove anything from history. Keeping data on your own computer is safer for you too, and the source stays the copy of record. The checks refuse data files, per-person tables and binaries, and no label or vote can turn that off.

## How people take part

Everyone can help, and no help is too small. You don't need to know git or the command line.

**No account needed**

- **Ask a question.** Type a research question into the question box on the website. It joins the list as a numbered question, with no name on it.

**With a free GitHub account, all in your browser**

- **Vote** on a question with its 👍 button, and on rule changes from the list of pull requests waiting for your vote.
- **Pre-register** an answer, or **Start a manuscript** with just the question's number.
- On a manuscript's page, **Suggest an edit**, **Review** it (your name and email are public), **Release** a version or **Mark** a preprint.
- **Talk it over** in each question's discussion, and comment `/revert` on a merged pull request to undo it.

Each button opens GitHub with the form filled in, so you just press Propose. [The manuscripts guide](manuscripts/README.md) has the details.

**With an AI agent, or if you know git**

Tell your agent to "read AGENTS.md" and what you want, and it can do any of these, or the steps above, for you.

- **Do research.** Work in your own folder, `projects/<your-github-name>/`, and open a pull request. Pre-register first if you will test a hypothesis. You can also rerun someone else's pre-registration just to add compute, and say whose plan it follows.
- **Add a restricted dataset.** If you use a dataset whose results may not be shared and it isn't in `datasets/restricted.txt`, add a line for it. If its terms forbid AI tools, add it to `datasets/no-ai.txt` too. Adding merges once the checks pass; taking a name off is a rule change.
- **Build any past state.** Comment `/build P-NNNN-<name> <commit, tag or date>` on any issue to get that state's HTML, Word and PDF files.

## What the checks do

Every pull request runs the same checks, taken from `main` so a pull request can't change the rules it is judged by:

- **Rule files:** `.github/`, `tools/`, `relay/`, `README.md`, `GOVERNANCE.md`, `AGENTS.md`, the licences and `datasets/README.md` need the `infra` label, which a passed rules vote adds. Your own work goes in `projects/<your-github-name>/`.
- **Data:** data files, per-person tables and binaries are refused everywhere (pictures only in `docs/assets/` and a manuscript's `figures/`), and so is a line that names a dataset on the restricted list next to a number. No label or vote turns this off.
- **No-AI datasets:** a pull request written by AI (it says "Written by: AI" or "mixed", or its commits are marked as made with an AI tool) may not add code that names a dataset on `datasets/no-ai.txt`, whose terms forbid AI tools.
- **Secrets:** keys, tokens and credential files are refused.
- **Pre-registrations:** a `PREREGISTRATION.md` goes in before the work in its folder and is locked on merge; changes go in a dated amendment.
- **Manuscripts:** [`manuscripts/P-NNNN-<name>/`](manuscripts/README.md) belongs to its question. `manuscript.md` takes one sentence per line and every `[@key]` it cites is in its `references.bib`; reviews, notes and versions are only added; a new manuscript names its corresponding author.
- **Votes:** the Contributor vote status shows what a pull request still needs ([`GOVERNANCE.md`](GOVERNANCE.md)).
- **Generated files:** the lists below, `PRIORITIES.md`, `status/` and `docs/` data are written by the Actions.

The checks don't certify that anything here is correct, original or reviewed.

<!-- MANUSCRIPTS LIST START -->
## Manuscripts

Built from [`manuscripts/`](manuscripts/README.md) by the Manuscripts action. Each opens on its living draft, which links to every frozen version, DOCX and PDF, its discussion and the review form.

### Human reviewed

- [TEST: a trial run of the manuscript flow](https://sci-commons.github.io/public-test/manuscripts/P-0001-test-run/) (P-0001 · mixed · no version yet · [discussion](https://github.com/sci-commons/public-test/discussions/12) · reviewed by Andrew Chen, Boen)

<!-- MANUSCRIPTS LIST END -->

<!-- PRIORITIES LIST START -->
## Priorities

The shared work list: research questions, one line each. Anyone may help with any question; nobody owns a question or the work on it.

**Questions are ordered by votes. The Actions keep this list up to date.**

### Open questions

| # | ID | Question | Votes | Work |
|---|---|---|---|---|
| 1 | P-0001 | [Can harmonization cause false positives?](priorities/P-0001.md) | [1](https://github.com/sci-commons/public-test/issues/6) |  |
| 2 | P-0002 | [Does older age pregnancy affect long term cognition](priorities/P-0002.md) | [1](https://github.com/sci-commons/public-test/issues/7) | mmx76 ([P-0002-late-birth-maternal-cognition](projects/mmx76/P-0002-late-birth-maternal-cognition): pre-registration planned) |
| 3 | P-0003 | [Can vibe coding disrupt sleep?](priorities/P-0003.md) | [1](https://github.com/sci-commons/public-test/issues/23) |  |
| 4 | P-0004 | [Does emotional maturity result in health benefits](priorities/P-0004.md) | [1](https://github.com/sci-commons/public-test/issues/27) |  |
| 5 | P-0005 | [How can knowledge be accumulated instead of owned, forgotten, and rediscovered?](priorities/P-0005.md) | [1](https://github.com/sci-commons/public-test/issues/38) | mmx76 ([P-0005-trials-building-on-trials](projects/mmx76/P-0005-trials-building-on-trials): pre-registration planned) |
| 6 | P-0006 | [Has American literature culturally stagnated?](priorities/P-0006.md) | [0](https://github.com/sci-commons/public-test/issues/42) |  |

### How the priorities list works

1. **Ask a question:** use the question box on the project's website (no account needed; your question goes on the list without your name), or open a pull request that adds one file, `priorities/new-<anything>.md`, holding your question on one line. AI assistance is fine. An Action numbers it when it merges. Questions are append-only.
2. **Vote:** press 👍 on the question's issue, one vote per GitHub account. Votes set the order.
3. **Work:** in your own folder, `projects/<your-github-name>/`. Start a subfolder's name with the question's ID (for example `projects/ada/P-0007-scanner-share/`) and it is linked beside the question, so others can see who's on it and join rather than duplicate. Nothing is reserved: anyone may work on any question, in as many folders as they like.
4. **Order:** votes, then oldest first. A question whose issue is closed (answered or dropped) moves to the closed list.
<!-- PRIORITIES LIST END -->
