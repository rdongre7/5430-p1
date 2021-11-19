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
    file = open(input_files[i])
    input_file = file.readlines()
    file.close()
    file = open(output_files[i])
    output_file = file.readlines()
    file.close()
    name = input_file[0][input_file[0].index(" ") + 1:].strip()
    res = None
    is_success = "SUCCESSFUL"
    for j, line in enumerate(input_file):
        line = line.strip()
        output_file[j] = output_file[j].strip()
        if "##" in line or "Query" not in line:
            if "##" in line:
                res = line[line.index(" ") + 1:]
            if line != output_file[j]:
                is_success = False
                break
        else:
            if res != output_file[j]:
                is_success = False
                break
    if not is_success:
        status = " - UNSUCCESSFUL, error in line " + str(j+1)
    else:
        status = " - SUCCESS"
    report.write(os.path.basename(
        input_files[i]) + " - " + name + status + "\n")
report.close()
