from collections import defaultdict, deque
import sys
import os


class Subject:
    def __init__(self):
        self.privs = {}
        self.privs["R"] = set()
        self.privs["W"] = set()
        self.privs["T"] = set()

    def add_access(self, type, obj):
        self.privs[type].add(obj)


class System:
    def __init__(self):

        # Maps a name of a subject to a Subject object. This allows for
        # propagation of access. In other words, by referring to subjects
        # as references instead of just by the immutable name, we can ensure that
        # privs are updated for subject s1 even if s1 is granted "take" access to
        # subject s2 before more privileges are added to s2.

        self.subjects = defaultdict(Subject)
        self.objects = set()

    def check_valid_command(self, input):
        if len(input) == 4:
            command = input[0]
            if command == "Add" or command == "Query":
                subj_name = input[1]
                obj = input[2]
                priv = input[3]
                if priv == "R" or priv == "W":
                    return subj_name not in self.objects and obj not in self.subjects
                elif priv == "T":
                    return subj_name not in self.objects and obj not in self.objects
        return False

    # DFS has O(V) time complexity where V = number of nodes.
    # While we do technically traverse through the privilege list that the subject
    # maintains in order to find out whether the required privilege is within the
    # current subject's privileges, these privileges are stored using a set which
    # has amortized O(1) time complexity. Thus, this doesn't contribute to
    # overall time complexity of the query operation.
    # What does contribute is number of subjects.
    # Here, each subject is a node, forming a directed graph between subjects.
    # Thus, the time complexity of the query(subj_name, obj_priv) operation is
    # O(N) where N = total number of subjects.

    def query(self, subj_name, obj, priv):
        # V = number of subjects, E = number of "take" privileges (since an edge is created for each "take" privilege)
        visited = set()  # size O(V)
        remaining = deque([subj_name])
        while len(remaining) != 0:
            curr_name = remaining.popleft()  # O(1)
            if curr_name not in visited:  # O(1)
                visited.add(curr_name)
                curr = self.subjects[curr_name]
                if obj in curr.privs[priv]:
                    return "YES"
                for subj_name in curr.privs["T"]:  # goes through each edge
                    if subj_name not in visited:
                        remaining.append(subj_name)  # O(1)
        return "NO"


def analyze(input_file):
    total_output = ""
    system = System()
    for line in input_file:
        line = line.strip()
        output = line
        input = line.split(", ")
        if system.check_valid_command(input):
            command, subj_name, obj, priv = input[0], input[1], input[2], input[3]
            subj = system.subjects[subj_name]
            if priv == "T":
                system.subjects[obj]
            else:
                system.objects.add(obj)
            if command == "Add":
                subj.add_access(priv, obj)
            else:
                exists_sequence = system.query(subj_name, obj, priv)
                output += " " + exists_sequence
        total_output += output + "\n"
    return total_output


def parse_input():
    input_filename = sys.argv[1]
    base_output_filename = sys.argv[2]
    directory = len(sys.argv) == 4 and sys.argv[3] == "analyze_dir"
    if directory:
        input_files = [input_filename + "/" + f for f in os.listdir(
            input_filename) if os.path.isfile(os.path.join(input_filename, f))]
        if not os.path.exists(base_output_filename):
            os.makedirs(base_output_filename)
    elif len(sys.argv) == 3:
        input_files = [input_filename]
        dir = os.path.dirname(base_output_filename)
        if not os.path.exists(dir):
            os.makedirs(dir)
    else:
        print("Unsupported arguments")
        return

    for file in input_files:
        try:
            with open(file, "r") as input_file:
                total_output = analyze(input_file)
        except FileNotFoundError:
            print("Input file " + file + " does not exist.")
            continue
        if directory:
            output_filename = base_output_filename + "/" + os.path.splitext(
                os.path.basename(file))[0] + "-output.txt"
        else:
            output_filename = base_output_filename
        with open(output_filename, "w") as output_file:
            output_file.write(total_output)


if __name__ == "__main__":
    parse_input()
