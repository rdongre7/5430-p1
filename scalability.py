with open("tests/16.txt", "w") as file:
    file.write("# Scalability test - 1 subject, 40 files\n")
    for i in range(1, 41):
        file.write("Add, s1, o" + str(i) + ", R\n")
    for i in range(1, 41):
        file.write("## Query, s1, o" + str(i) + ", R YES\n")
        file.write("Query, s1, o" + str(i) + ", R\n")
with open("tests/17.txt", "w") as file:
    file.write("# Scalability test - 40 subjects, 1 file\n")
    for i in range(1, 41):
        file.write("Add, s" + str(i) + ", o1, R\n")
    for i in range(1, 41):
        file.write("## Query, s" + str(i) + ", o1, R YES\n")
        file.write("Query, s" + str(i) + ", o1, R\n")
with open("tests/18.txt", "w") as file:
    file.write(
        "# Scalability test with chain - 40 subjects, last subject has 40 files\n")
    for i in range(1, 40):
        file.write("Add, s" + str(i) + ", s" + str(i+1) + ", T\n")
    for i in range(1, 41):
        file.write("Add, s40, o" + str(i) + ", R\n")
    for i in range(1, 41):
        file.write("## Query, s1, o" + str(i) + ", R YES\n")
        file.write("Query, s1, o" + str(i) + ", R\n")
with open("tests/19.txt", "w") as file:
    file.write(
        "# Scalability test with cycle - 40 subjects, first subject has 40 files\n")
    for i in range(1, 40):
        file.write("Add, s" + str(i) + ", s" + str(i+1) + ", T\n")
    file.write("Add, s40, s1, T\n")
    for i in range(1, 41):
        file.write("Add, s1, o" + str(i) + ", R\n")
    for i in range(1, 41):
        file.write("## Query, s2, o" + str(i) + ", R YES\n")
        file.write("Query, s2, o" + str(i) + ", R\n")
with open("tests/20.txt", "w") as file:
    file.write("# Scalability test - 40 subjects, 1 file\n")
    for i in range(1, 41):
        file.write("Add, s" + str(i) + ", o1, R\n")
    for i in range(1, 41):
        file.write("## Query, s" + str(i) + ", o1, R YES\n")
        file.write("Query, s" + str(i) + ", o1, R\n")
