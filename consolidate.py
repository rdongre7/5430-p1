import os
input_filename = "tests"
input_files = sorted([input_filename + "/" + f for f in os.listdir(input_filename) if os.path.isfile(
    os.path.join(input_filename, f))])
output = ""
for input_file in input_files:
    with open(input_file, "r") as file:
        for line in file.readlines():
            output += line
    output += "\n\n"
with open("consolidated.txt", "w") as output_file:
    output_file.write(output)
