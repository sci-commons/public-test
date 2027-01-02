"""The sample of each comparison: people, age and sex by group. Usage: python3 sample.py TABLES.npz OUT.tsv"""
import sys
import numpy as np

z = np.load(sys.argv[1]); big = [("ABIDE I and II", "abide", "Autism", "Typical development"), ("ds003653", "ds003653", "Depression", "Healthy"), ("ds007694", "ds007694", "High schizotypy", "Low schizotypy"),
                                 ("ds004466", "ds004466", "Synesthesia", "Controls"), ("ds003568", "ds003568", "Depression, adolescents", "Healthy adolescents"),
                                 ("ds002862", "ds002862", "Reading or spelling difficulty", "Typical readers"), ("ds004837", "ds004837", "First-episode psychosis", "Healthy")]
with open(sys.argv[2], "w") as o:
    o.write("dataset\tgroup\tpeople\tmen\tage, mean\tage, SD\n")
    def line(name, label, k, w):
        a = z[f"{k}/age"][w]; o.write(f"{name}\t{label}\t{w.sum()}\t{int(z[f'{k}/sex'][w].sum())}\t{a.mean():.1f}\t{a.std(ddof=1):.1f}\n")
    for label, w in (("65 and over", z["pan/age"] >= 65), ("Under 65", z["pan/age"] < 65), ("Men", z["pan/sex"] == 1), ("Women", z["pan/sex"] == 0)):
        line("Precision Aging Network", label, "pan", w)
    for name, k, a, b in big:
        g = z[f"{k}/group"]; line(name, a, k, g); line(name, b, k, ~g)
