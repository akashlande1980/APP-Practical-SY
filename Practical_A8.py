
with open("input.txt", "r") as file:
    lines = file.readlines()

print("Total number of lines:", len(lines))

print("\nFirst two lines:")
for line in lines[:2]:
    print(line.strip())

with open("output.txt", "w") as file:
    file.writelines(lines[:2])

print("\nFirst two lines have been written to output.txt")
