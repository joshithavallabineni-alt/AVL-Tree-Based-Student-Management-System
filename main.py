# Create the tree
t = AVLTree()

# 1️⃣ Insert students
t.insert(Student(101, "Alice", 9.1, "CS", 2, 4, ["DS", "Math"]))
t.insert(Student(102, "Bob", 8.7, "CS", 2, 4, ["Math", "AI"]))
t.insert(Student(103, "Charlie", 9.5, "EE", 3, 5, ["Circuits", "Signals"]))
t.insert(Student(104, "David", 8.9, "ME", 1, 2, ["Thermodynamics"]))
t.insert(Student(105, "Eve", 9.3, "CS", 3, 6, ["AI", "ML"]))

print("Initial Students (In-Order by SID):")
t.displayStudents()
print("\nTotal Students:", t.totalStudents())

# 2️⃣ Update student details by SID
# Add subjects
t.addSub(101, "OS")
t.addSub(104, ["Mechanics", "CAD"])
# Remove a subject
t.removeSub(102, "AI")
# Update CGPA
t.updateCGPA(103, 9.6)
# Update year and semester
t.update_year_semester(105, 4, 7)

print("\nAfter Updating Student Details:")
t.displayStudents()

# 3️⃣ Delete a student record
t.delete(102)  # Delete Bob
print("\nAfter Deleting SID 102 (Bob):")
t.displayStudents()
print("Total Students:", t.totalStudents())

# 4️⃣ Display top k students by CGPA
print("\nTop 3 Students by CGPA:")
t.topCGPA(3)

# 5️⃣ Display top k students in CS degree by CGPA
print("\nTop 2 CS Students by CGPA:")
t.DegreeTopCGPA("CS", 2)

# 6️⃣ Count total students in EE program
print("\nTotal EE Students:", t.totalDegree("EE"))

# 7️⃣ Count students taking 'AI' subject
print("Total Students taking AI:", t.totalSub("AI"))
