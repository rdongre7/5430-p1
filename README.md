# P1 - Ruchika Dongre and Mahika Kudlugi

## CS 5430, Fall 2021

### Execution instructions

- Run in bash shell or modify permissions so that script is runnable (`chmod u+x analyze.sh`)
- Execute command: `./analyze.sh <path_to_input_file> <path_to_output_file>`
  - Ex: `./analyze.sh tests/1.txt output/1.txt`. Note that this will not run if the "output" directory has not yet been created. 
- You can also input an entire directory! Execute command: `./analyze.sh <path_to_input_dir> <path_to_output_dir> analyze_dir`
  - Ex. `./analyze.sh tests output analyze_dir`. Note that this will create the output directory if it has not yet been created.
- We have also implemented a testing framework to detect accuracy on tests. Simply first run the "analyze.sh" script (to generate output files for each dir), then run  
