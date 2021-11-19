import os
import sys
input_filename = sys.argv[1]
output_filename = sys.argv[2]
input_files = sorted([input_filename + "/" + f for f in os.listdir(input_filename) if os.path.isfile(
    os.path.join(input_filename, f))])
output_files = sorted([output_filename + "/" + f for f in os.listdir(output_filename) if os.path.isfile(
    os.path.join(output_filename, f))])
report = open("report.txt", "w")
for i in range(len(input_files)):
    input_file = open(input_files[i], "r")
    output_file = open(output_files[i], "r").readlines()
    res = None
    is_success = "SUCCESSFUL"
    for j, line in enumerate(input_file):
        line = line.strip()
        output_file[j] = output_file[j].strip()
        if "##" in line:
            res = line.split(" ")[1]
        if "Query" not in line:
            if line != output_file[j]:
                is_success = False
                break
        else:
            tokens = output_file[j].split(" ")
            if res != tokens[len(tokens) - 1]:
                is_success = False
                break
    if not is_success:
        status = " - UNSUCCESSFUL, error in line " + str(j+1)
    else:
        status = " - SUCCESS"
    report.write("Test " + str(i+1) + status + "\n")
