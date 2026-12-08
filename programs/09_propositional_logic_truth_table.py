
print("P\tQ\tAND\tOR\tNOT P\tNOT Q\tP -> Q")

values = [True, False]

for p in values:
    for q in values:
        print(p, q, p and q, p or q,
              not p, not q, (not p) or q, sep="\t")
