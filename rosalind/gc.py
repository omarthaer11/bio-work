def gc_content(seq):
    return (seq.count("G") + seq.count("C")) / len(seq) * 100

best_name = ""
best_gc = 0
name = ""
seq = ""
for line in open("gc.txt"):
    line = line.strip()
    if line.startswith(">"):
        if seq != "":
            gc = gc_content(seq)
            if gc > best_gc:
                best_name = name
                best_gc = gc
        name = line[1:]
        seq = ""
    else:
        seq = seq + line
gc = gc_content(seq)
if gc > best_gc:
    best_name = name
    best_gc = gc
print(best_name)
print(round(best_gc, 6))
