dna = open("revc.txt").read().strip()
comp = dna.replace("A", "t").replace("T", "a").replace("G", "c").replace("C", "g").upper()
print(comp[::-1])
