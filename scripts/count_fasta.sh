for f in ../raw_data/*.fasta; do
  echo "$f"
  grep -c ">" $f
done
