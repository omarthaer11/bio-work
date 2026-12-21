echo "Counting reads in: $1"
grep -c "^@read" $1
