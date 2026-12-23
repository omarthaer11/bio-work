path = "../raw_data/genes.fasta"
for line in open(path):
    line = line.strip()
    if line.startswith(">"):
        print("Name:", line[1:])
    else:
        print("Length:", len(line))
