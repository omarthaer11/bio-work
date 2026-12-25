def gc_content(seq):
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
    return round(gc, 2)

def reverse_complement(seq):
    comp = seq.replace("A", "t").replace("T", "a").replace("G", "c").replace("C", "g").upper()
    return comp[::-1]

print(gc_content("ATGCGATACGCTTGA"))
print(reverse_complement("ATGCGATACGCTTGA"))
print(gc_content("GGGCCC"))

