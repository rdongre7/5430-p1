#! /bin/bash
if [[ $3 == run_tests ]]
then
  python3 test.py $1 $2
elif [[ $3 == analyze_run_tests ]]
then
  python3 analyzer.py $1 $2 analyze_dir 
  python3 test.py $1 $2 
else 
  python3 analyzer.py $1 $2 $3
fi 
