
import re

file = open("input.txt", "r")
text = file.read()
file.close()

emails = re.findall(r'\b[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}\b', text)

print("Valid email addresses found:")

for e in emails:
    print(e)

print("\nTotal email addresses:", len(emails))
