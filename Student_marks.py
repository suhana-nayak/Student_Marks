print("="*40)
print("  STUDENT GRADE MANAGEMENT")
print("="*40)

students = []
subject_count = 5

# ---------- INPUT ----------
n = int(input("\nHow many students? "))

for i in range(n):
    print(f"\nStudent {i+1}:")
    
    name = input("Name: ").capitalize()
    roll = int(input("Roll Number: "))
    
    print("Enter marks (out of 100):")
    
    marks = []
    for s in range(subject_count):
        m = float(input(f"  Subject {s+1}: "))
        marks.append(m)
    
    total = sum(marks)
    avg = total / subject_count
    percentage = avg
    
    # ---------- GRADE ----------
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"
    
    status = "Pass" if percentage >= 40 else "Fail"
    
    students.append({
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "avg": avg,
        "percentage": percentage,
        "grade": grade,
        "status": status
    })


# ---------- GRADE REPORT ----------
print("\n" + "="*80)
print("GRADE REPORT")
print("="*80)

for s in students:
    print(f"\nName: {s['name']}")
    print(f"Roll No: {s['roll']}")
    print(f"Marks: {s['marks']}")
    print(f"Total: {s['total']:.2f} | Average: {s['avg']:.2f} | Percentage: {s['percentage']:.2f}%")
    print(f"Grade: {s['grade']} | Status: {s['status']}")
    print("-"*80)


# ---------- CLASS STATISTICS ----------
print("\n" + "="*80)
print("CLASS STATISTICS")
print("="*80)

percentages = []

for s in students:
    percentages.append(s["percentage"])

passed = 0
failed = 0

for s in students:
    if s["status"] == "Pass":
        passed += 1
    else:
        failed += 1

print(f"Total Students: {n}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

print(f"\nClass Average: {sum(percentages)/n:.2f}%")
print(f"Highest Percentage: {max(percentages):.2f}%")
print(f"Lowest Percentage: {min(percentages):.2f}%")


# ---------- TOP PERFORMERS ----------
print("\n" + "="*80)
print("TOP PERFORMERS")
print("="*80)

top_students = students.copy()

for i in range(len(top_students)):
    for j in range(i + 1, len(top_students)):
        if top_students[i]["percentage"] < top_students[j]["percentage"]:
            top_students[i], top_students[j] = top_students[j], top_students[i]

for i, s in enumerate(top_students[:3]):
    print(f"{i+1}. {s['name']} - {s['percentage']:.2f}%")


# ---------- SUBJECT ANALYSIS ----------
print("\n" + "="*80)
print("SUBJECT WISE ANALYSIS")
print("="*80)

for i in range(subject_count):
    total = 0
    for s in students:
        total += s["marks"][i]
    subject_avg = total / n

    print(f"Subject {i+1}: Average = {subject_avg:.2f}")

# ---------- SEARCH ----------
print("\n" + "="*80)
search = input("Search for a student? (y/n): ")

if search.lower() == "y":

    key = input("Enter name or roll number: ")

    found = False

    for i in range(len(students)):

        if key.lower() == students[i]["name"].lower() or key == str(students[i]["roll"]):

            print("\nFound!")
            print("Name:", students[i]["name"])
            print("Roll:", students[i]["roll"])
            print("Percentage:", format(students[i]["percentage"], ".2f"), "%")
            print("Grade:", students[i]["grade"])

            found = True
            break

    if found == False:
        print("Student not found.")


print("\n" + "="*80)
print("Thank you for using the system!")
print("="*80)