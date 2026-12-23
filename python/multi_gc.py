path = "../raw_data/multi.fasta"
name = ""
seq = ""
for line in open(path):
    line = line.strip()
    if line.startswith(">"):
        if seq != "":
            gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
            print(name, "GC%:", round(gc, 2))
        name = line[1:]
        seq = ""
    else:
        seq = seq + line
gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
print(name, "GC%:", round(gc, 2))
