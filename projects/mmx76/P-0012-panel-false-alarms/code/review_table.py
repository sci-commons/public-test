"""The targeted review behind the P-0012 manuscript: one row per PubMed record, from the screening tables. Written by AI (Claude).
    python3 review_table.py screening_dir ../results/review_of_brain_chart_studies.tsv"""
import sys
import pandas as pd

# An earlier version of a study -> the version that is counted
SAME = {42990499: 43193498, 39149253: 40204235, 40909506: 41729967, 40585075: 41451870, 38948832: 40274815, 36711551: 37819650, 37662280: 40235115, 39010871: 40235115}
CHANGE = {41647216}                                    # flags a change between two visits, not one scan
KEEP = dict(pmid="pmid", first_author="first_author", year="year", journal="journal", doi="doi", status="status", counted_as="counted_as", disorder="group_studied", cutoff="cutoff", cutoff_group="cutoff_group",
            n_measures="measures", correction="correction_within_person", controls_any_pct="healthy_people_with_any_flag")


def cutoff_group(r):
    c = r.cutoff
    if r.within_person_correction.startswith("FDR"): return "FDR only"
    if c.startswith(("centile <5", "below 5th")): return "5th or 95th centile"
    if "2.6" in c[:12] or "2.58" in c: return "about 2.6 SD"
    if any(k in c for k in ("1.96", "2.5", ">2", ">=2", "<-2")): return "about 2 SD"
    return "not stated"


def correction(r):
    w = r.within_person_correction
    if w.startswith("FDR"): return "FDR"
    if w.startswith("NONE;"): return "none, with FDR as a check"
    if w.startswith("OTHER"): return "minimum cluster size"
    return "none"


def main(src, dst):
    t = pd.concat([pd.read_csv(f"{src}/out{i}.tsv", sep="\t", quoting=3, dtype=str, keep_default_na=False) for i in range(1, 6)]); t["pmid"] = t.pmid.astype(int)
    assert len(t) == t.pmid.nunique() == 248
    t.loc[t.pmid.isin(CHANGE), "status"] = "NO_FLAG"; f = t.status == "FLAG"
    t["counted_as"] = [str(SAME[p]) if p in SAME and s else "" for p, s in zip(t.pmid, f)]
    t["cutoff_group"] = [cutoff_group(r) if r.status == "FLAG" else "" for r in t.itertuples()]; t["correction"] = [correction(r) if r.status == "FLAG" else "" for r in t.itertuples()]
    for c in ("disorder", "cutoff", "n_measures", "controls_any_pct"): t.loc[t.status != "FLAG", c] = ""
    t["disorder"] = t.disorder.str.replace(r" \(UK Biobank\)", "", regex=True)          # the table is about methods, not that cohort's data
    t = t.rename(columns=KEEP)[list(KEEP.values())].sort_values(["status", "year", "first_author"]); t.to_csv(dst, sep="\t", index=False)
    u = t[(t.status == "FLAG") & (t.counted_as == "")]
    print(t.status.value_counts(), len(u), u.cutoff_group.value_counts(), u.correction_within_person.value_counts(), sep="\n"); print(u[u.cutoff_group.isin(["not stated"])].cutoff.tolist()); print(u.groupby("cutoff_group").cutoff.unique().to_dict())


if __name__ == "__main__":
    main(*sys.argv[1:3])
