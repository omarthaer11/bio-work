dna = "ATGCGATACGCTTGA"
print("RNA:", dna.replace("T", "U"))
print("Reversed:", dna[::-1])
comp = dna.replace("A", "t").replace("T", "a").replace("G", "c").replace("C", "g").upper()
print("Complement:", comp)
print("Reverse complement:", comp[::-1])
