import os
print("science-notes")
with open("science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())
print("word count")
with open("maths-notes.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words))
        print(line.strip())
print("----merging notes----")
if os.path.exists("all-notes.txt"):
    print("all-notes.txt already exists")
else:
    print("not found")
content = ""
with open("science-notes.txt", "r") as f:
    content += f.read() + "\n"
with open("maths-notes.txt", "r") as f:
    content += f.read() + "\n" 
with open("all-notes.txt", "w") as out:
    out.write(content)
print("save to all notes")
