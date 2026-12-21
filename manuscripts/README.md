# Manuscripts

Each manuscript is one living file, `manuscript.md`, in a folder that starts with its question's number. A question can have several manuscripts: a group with a different take starts its own beside the others. Anyone edits it by pull request and git records every edit. Whoever starts it is its corresponding author, who answers for its released versions, not its drafts, and decides when to release one ([`../GOVERNANCE.md`](../GOVERNANCE.md)).

**How a manuscript works** (the same two lines sit beside the buttons on each manuscript's page):

1. **Edit:** Anyone can suggest an edit. It merges once the checks pass, and anyone can undo a merged change with /revert.
2. **Release:** The corresponding author releases a version when they're ready. They answer only for versions they post as preprints or publish, not drafts or other releases.

```
manuscripts/P-NNNN-<short-name>/
  README.md               "# <title>", "Question: P-NNNN", "Corresponding author: Name <email> (@account)",
                          and any number of "Discussion: <link>" lines
  manuscript.md           the living text, one sentence per line
  references.bib          the papers it cites as [@key]
  reviews/ai/  reviews/human/  verifications/human/
                          reviews and checks of the numbers, one file each
  notes/ai/  notes/human/ responses, change notes and anything else
  versions/vN.md          released versions; the website keeps every one
  status/YYYY-MM-DD-preprint.md, YYYY-MM-DD-published.md
  figures/  archive/      images, and earlier drafts kept for the record
```

- **Start one** with the **Start a manuscript** link on the website: give the question's number and your GitHub account, and GitHub opens the new folder's `README.md`, filled in. List the pre-registrations it reports under its heading, then add `manuscript.md` and, if it cites anything, `references.bib`. Or copy them yourself from [`.github/manuscript-template/`](../.github/manuscript-template/), and put your name, email and GitHub account on the `Corresponding author:` line. A new manuscript waits for a yes from one other contributor, or 7 days with no objection. Every question and every manuscript gets its own GitHub Discussion automatically; add `Discussion:` lines to the `README.md` to link more.
- **Edit the text** in `manuscript.md`. Keep one sentence per line: git compares lines, so two people only collide when they change the same sentence. The check refuses an added line that holds two sentences.
- **Cite** a paper as `[@key]`, with its entry in the manuscript's `references.bib` (reference managers and Google Scholar export BibTeX). The check refuses a key that isn't there, and the website lists the references at the end of the text.
- **Edits merge once the checks pass.** Your very first change to the repository waits for one yes, or 7 days with no objection. Anyone can comment `/revert` on a merged pull request to open an undo, and the **Recent changes** link under each living draft lists every edit, who made it and when. To hear about changes, press **Watch** on the repository's GitHub page.
- **Disagreements** over wording go to the manuscript's discussion board. If an edit by someone else merged first, fix the conflict in GitHub's "Resolve conflicts" editor in the browser.
- **Say who wrote it.** A pull request that changes the text has a line `Written by: AI`, `Written by: human` or `Written by: mixed` in its description (the template has it). It's on trust: nothing checks it. The merge records it, and the website shows each manuscript as AI-written, human-written or mixed. A first draft written entirely by AI is fine.
- **Only added, never edited:** reviews, verifications, notes, versions, status files and the archive. Text written with AI tools goes under `ai/`, and text people wrote themselves under `human/`; this is on trust.
- **Reviews are suggestions.** Nobody has to act on one, and a review never blocks an edit, a merge or a version. A human review or verification starts with a header naming the person and their email, both public, and is listed on the manuscript's page:

  ```
  ---
  reviewer: Ada Lovelace <ada@example.org>
  date: 2026-12-19
  version: v2
  scope: what was reviewed or which numbers were re-derived
  ---
  ```

  The review form on each manuscript's web page files one for you, from text or from a DOCX or PDF with comments, charts and tables.
- **A version** is a pull request that adds only `versions/vN.md` (a short note on what's in it); the **Release this draft** button opens it. It merges when the corresponding author opens it or approves it. The website freezes the text as it stood when it merged, at `manuscripts/<folder>/vN/`, with what changed since the version before, and never rebuilds it.
- **Any past state** can be built on request: comment `/build <folder> <commit, tag or date>` on any issue.
- **Other files** (a to-do list, say) are up to the people working on the manuscript.
- **Preprint and Published badges** are for released versions only. The corresponding author adds `status/YYYY-MM-DD-preprint.md` or `-published.md`, starting with `by: Name`, `venue: <server or journal>` and `version: vN` (a released version), and `link: https://...` once it's out. The check refuses a status that names no released version, so only a released version is ever posted as the commons' work.
- **Check your target journal's preprint policy before you release a version.** A few journals refuse papers that are already public, and a draft on GitHub may not count as a preprint server, so posting each released version to a real preprint server fits the usual rules best.

## Authorship

Authorship is optional; research is its own reward. Nothing guarantees it: not an edit, not a review, not a vote, not a listing on the page. Whoever starts a manuscript is its corresponding author and decides co-authorship based on contributions. Authors answer only for versions they post as preprints or publish, not drafts or other releases. An AI is not a person, so an agent is never an author and a fully AI-written manuscript has no authors: the website shows it as AI-written with no author list, and joining it makes no one an author. Most journals require human authors, so a fully AI-written manuscript stays on the website unless people make substantial contributions of their own.

## Deciding authors

This is guidance, not a check.

1. **Criteria:** contributions are judged by [CRediT roles](https://credit.niso.org/), such as conceptualization, methodology, software, formal analysis, writing and review, so "substantial" means the same thing to everyone.
2. **The record:** git history and the signed reviews show who did what, so nobody argues from memory.
3. **A week to speak up:** before posting a preprint, the corresponding author posts the proposed author list in the manuscript's discussion, with each person's CRediT roles. It stays open a week for concerns.
4. **Thanks for the rest:** everyone who contributed but isn't an author is acknowledged by name.

The website opens each manuscript on its living draft and lists it as Published, Preprint, Human reviewed (a person reviewed its newest version) or Pending human review, with links to every version, every edit and its discussion. `tools/build_manuscript.py` builds the pages; nothing in a manuscript is executed.
