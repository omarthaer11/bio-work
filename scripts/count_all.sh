for f in ../raw_data/*.fastq; do
  bash count_reads.sh $f
done
