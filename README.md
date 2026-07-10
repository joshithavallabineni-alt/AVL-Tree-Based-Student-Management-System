# AVL Tree-Based Student Management System

A Python-based Student Management System that leverages an **AVL Tree** for efficient storage, retrieval, and management of student records. By maintaining a balanced binary search tree, the system ensures logarithmic-time operations for insertion, deletion, and search, making it suitable for managing large collections of student data.

---

## Features

- Student record insertion with automatic AVL balancing
- Fast student search using Student ID
- Update student CGPA
- Update academic year and semester
- Add or remove enrolled subjects
- Delete student records while maintaining AVL balance
- Display all student records in sorted order
- Retrieve Top-K students based on CGPA
- Retrieve Top-K students within a specific academic program
- Count students by degree/program
- Count students enrolled in a particular subject

---

## Data Structure Used

The project is implemented using an **AVL Tree**, a self-balancing Binary Search Tree (BST).

The AVL Tree automatically performs rotations after insertions and deletions to maintain a balanced structure.

Supported rotations:

- Left Rotation (LL)
- Right Rotation (RR)
- Left-Right Rotation (LR)
- Right-Left Rotation (RL)

Maintaining balance guarantees efficient search and update operations.

---

## Project Structure

```
avl-student-management/
│
├── models/
│   └── student.py
│
├── data_structures/
│   └── avl_tree.py
│
├── main.py
│
├── README.md
└── .gitignore
```

---

## Student Attributes

Each student record stores:

- Student ID
- Name
- CGPA
- Academic Program
- Year
- Semester
- Enrolled Subjects

---

## Functionalities

### Insert Student

Adds a new student while automatically rebalancing the AVL Tree.

### Search Student

Searches for a student using the Student ID.

### Update Student Information

- Update CGPA
- Update Academic Year
- Update Semester

### Subject Management

- Add new subjects
- Remove enrolled subjects

### Delete Student

Removes a student record while preserving AVL Tree balance.

### Ranking

- Display Top-K students by CGPA
- Display Top-K students within a selected academic program

### Statistics

- Total number of students
- Students belonging to a specific program
- Students enrolled in a particular subject

---

## Time Complexity

| Operation | Complexity |
|-----------|-----------:|
| Insert | **O(log n)** |
| Delete | **O(log n)** |
| Search | **O(log n)** |
| Update | **O(log n)** |
| In-order Traversal | **O(n)** |
| Top-K Ranking | **O(n log n)** |

---

## Technologies Used

- Python
- AVL Tree
- Binary Search Tree
- Object-Oriented Programming (OOP)

---

## Sample Workflow

1. Create the AVL Tree.
2. Insert student records.
3. Search students using Student ID.
4. Update student information.
5. Add or remove subjects.
6. Delete student records.
7. Display Top-K students based on CGPA.
8. Generate statistics.

---

## Future Improvements

- Graphical User Interface (GUI)
- Database integration (MySQL/PostgreSQL)
- File-based persistence (CSV/JSON)
- Import and export student records
- Advanced filtering and search
- Student attendance and grading modules

---

## Learning Outcomes

This project demonstrates practical implementation of:

- Self-balancing Binary Search Trees
- AVL Rotations
- Tree Traversals
- Heap-based Sorting
- Object-Oriented Programming
- Algorithm Analysis and Time Complexity
- Academic Record Management

---

## Author

**Joshitha Vallabineni**

Indian Institute of Technology Palakkad

---

## License

This project is intended for educational and learning purposes.
