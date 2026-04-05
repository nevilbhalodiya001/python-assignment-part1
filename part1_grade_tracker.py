print("\n--- task 1 ---\n")
# cleaning the raw student data

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned = []

for s in raw_students:
    n = s["name"].strip().title()
    r = int(s["roll"])
    # splitting the marks string by comma and converting to int
    m = s["marks_str"].split(", ")
    m = [int(x) for x in m]

    # checking if all words in name are only alphabets
    words = n.split()
    valid = True
    for w in words:
        if not w.isalpha():
            valid = False

    if valid:
        print(n + " - ✓ Valid name")
    else:
        print(n + " - ✗ Invalid name")

    print("================================")
    print("Student : " + n)
    print("Roll No : " + str(r))
    print("Marks   : " + str(m))
    print("================================")
    print()

    cleaned.append({"name": n, "roll": r, "marks": m})

# printing name in upper and lower for roll 103
for s in cleaned:
    if s["roll"] == 103:
        print("ALL CAPS  :", s["name"].upper())
        print("lowercase :", s["name"].lower())

print("\n--- task 2 ---\n")

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# looping through and assigning grade to each subject
for i in range(len(subjects)):
    m = marks[i]
    if m >= 90:
        g = "A+"
    elif m >= 80:
        g = "A"
    elif m >= 70:
        g = "B"
    elif m >= 60:
        g = "C"
    else:
        g = "F"
    print(subjects[i], ":", m, "->", g)

total = sum(marks)
avg = round(total / len(marks), 2)
print("\nTotal :", total)
print("Average :", avg)

# highest and lowest marks
hi = max(marks)
lo = min(marks)
print("Highest :", subjects[marks.index(hi)], "("+str(hi)+")")
print("Lowest  :", subjects[marks.index(lo)], "("+str(lo)+")")

# while loop for adding new subjects
print("\nAdd new subjects. Type 'done' to stop.\n")

added = 0
while True:
    sname = input("Subject name: ")
    if sname.lower() == "done":
        break

    minput = input("Marks for " + sname + " (0-100): ")

    # making sure input is a number
    if not minput.isnumeric():
        print("not a valid number, try again")
        continue

    val = int(minput)
    if val < 0 or val > 100:
        print("marks should be 0 to 100 only")
        continue

    subjects.append(sname)
    marks.append(val)
    added += 1
    print("added", sname, ":", val)

new_avg = round(sum(marks) / len(marks), 2)
print("\nsubjects added:", added)
print("new average:", new_avg)

print("\n--- task 3 ---\n")

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print(f"{'Name':<18}| {'Average':<8}| Status")
print("-" * 40)

passed = 0
failed = 0
all_avgs = []
topper = ""
top_avg = 0

for name, ml in class_data:
    a = round(sum(ml) / len(ml), 2)
    all_avgs.append(a)

    if a >= 60:
        st = "Pass"
        passed += 1
    else:
        st = "Fail"
        failed += 1

    if a > top_avg:
        top_avg = a
        topper = name

    print(f"{name:<18}|  {a:<7}| {st}")

cavg = round(sum(all_avgs) / len(all_avgs), 2)
print("\nPassed:", passed)
print("Failed:", failed)
print("Topper:", topper, "("+str(top_avg)+")")
print("Class avg:", cavg)

print("\n--- task 4 ---\n")

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# step 1 strip whitespace first
clean_essay = essay.strip()
print("Stripped:\n", clean_essay, "\n")

# step 2 title case
print("Title Case:\n", clean_essay.title(), "\n")

# step 3 count python - already lowercase so just count directly
c = clean_essay.count("python")
print("python appears", c, "times\n")

# step 4 replace python with Python 🐍
rep = clean_essay.replace("python", "Python 🐍")
print("After replace:\n", rep, "\n")

# step 5 split into sentences
sens = clean_essay.split(". ")
print("Sentences list:\n", sens, "\n")

# step 6 print numbered with dot at end
print("Numbered:")
for i, s in enumerate(sens, 1):
    if not s.endswith("."):
        s = s + "."
    print(str(i) + ". " + s)
