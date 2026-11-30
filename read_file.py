file = open("items.txt", "r")
for line in file:
    line = line.strip
    print(line)
file.close()