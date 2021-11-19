# P1 - Ruchika Dongre and Mahika Kudlugi

## CS 5430, Fall 2021

### Execution instructions

1. Run in bash shell or modify permissions so that script is runnable (`chmod u+x analyze.sh`)
2. Execute command: `./analyze.sh <path_to_input_file> <path_to_output_file>`
   - Ex: `./analyze.sh tests/1.txt output/1.txt`. Note that this will not run if the "output" directory has not yet been created.

#### Extra features

- You can also input an entire directory. Execute command: `./analyze.sh <path_to_input_dir> <path_to_output_dir> analyze_dir`
  - Ex. `./analyze.sh tests output analyze_dir`. Note that this will create the output directory if it has not yet been created.
- We have also implemented a testing framework to automatically run and detect accuracy on tests. Simply first run the "analyze.sh" script (to generate output files for each dir), then execute command: `./analyze.sh <path_to_input_dir> <path_to_output_dir> run_tests`. The report will be generated in a file called `report.txt`.
  - Ex. `./analyze.sh tests output run_tests`. Note that this will create the output directory if it has not yet been created.
- Finally, if you would like to run both commands sequentially, simply execute command `./analyze.sh <path_to_input_dir> <path_to_output_dir> generate_run_tests`. (This only works when directory arguments are passed in.)
  - Ex. `./analyze.sh tests output generate_run_tests`. Note that this will create the output directory if it has not yet been created.

### Input file format  

- Any incorrectly formatted command will be treated as a comment in accordance with the project spec. 
- However, for continuity, intentional comments should begin with a #, followed by a space (see tests for examples). 
- For automated testing:
  - The first line of a test file (correctly commented) will be treated as a name.
  - To test "QUERY" operations with expected output, put the expected output in the line above the QUERY op with "##" preceding the output (see tests for examples).
