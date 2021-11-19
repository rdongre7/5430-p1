# Access for all privs has O(1) time complexity
from collections import defaultdict
import sys
import os

# create dictionary mapping subject name to Analyzer object


class Subject:
    def __init__(self):
        self.privs = {}
        self.privs["R"] = set()
        self.privs["W"] = set()
        self.privs["T"] = set()

    def add_access(self, type, obj):
        self.privs[type].add(obj)


subjects = defaultdict(Subject)
objects = set()


def check_valid_command(input):
    command = input[0]
    if len(input) == 4 and (command == "Add" or command == "Query"):
        subj_name = input[1]
        obj = input[2]
        priv = input[3]
        if priv == "R" or priv == "W":
            return not (subj_name in objects or obj in subjects)
        elif priv == "T":
            return not (subj_name in objects or obj in objects)
    return False

# DFS, O(N) worst case


def query(subj_name, obj, priv):
    visited = set()
    remaining = [subj_name]
    while len(remaining) != 0:
        curr_name = remaining.pop()
        visited.add(curr_name)
        curr = subjects[curr_name]
        if obj in curr.privs[priv]:
            return "YES"
        for subj_name in curr.privs["T"]:
            if subj_name not in visited and subj_name in subjects:
                remaining.append(subj_name)
    return "NO"


# Questions
# 1) what happens if take privilege is requested for a subject that hasn't
# been defined yet? E.g. (A, B, T) but B doesn't yet exist
input_filename = sys.argv[1]
base_output_filename = sys.argv[2]
directory = len(sys.argv) == 4 and sys.argv[3] == "analyze_dir"
if directory:
    input_files = [input_filename + "/" + f for f in os.listdir(input_filename) if os.path.isfile(
        os.path.join(input_filename, f))]
    if not os.path.exists(base_output_filename):
        os.makedirs(base_output_filename)
else:
    input_files = [input_filename]
for file in input_files:
    with open(file) as input_file:
        total_output = ""
        for line in input_file:
            line = line.strip()
            output = line
            input = line.split(", ")
            if check_valid_command(input):
                command = input[0]
                subj_name = input[1]
                obj = input[2]
                priv = input[3]
                subj = subjects[subj_name]
                if priv == "T":
                    subjects[obj]
                else:
                    objects.add(obj)
                if command == "Add":
                    subj.add_access(priv, obj)
                else:
                    exists_sequence = query(subj_name, obj, priv)
                    output += " " + exists_sequence
            total_output += output + "\n"
    if directory:
        output_filename = base_output_filename + "/" + os.path.splitext(
            os.path.basename(file))[0] + "_output.txt"
    else:
        output_filename = base_output_filename
    with open(output_filename, "w") as output_file:
        output_file.write(total_output)
