path = "../raw_data/genes.fasta"
for line in open(path):
    line = line.strip()
    if line.startswith(">"):
        name = line[1:]
    else:
        gc = (line.count("G") + line.count("C")) / len(line) * 100
        print(name, "GC%:", round(gc, 2))
