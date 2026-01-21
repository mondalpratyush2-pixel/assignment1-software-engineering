# Library Book Management System

This project implements a small **Library Book Management System** using a **three-sprint Agile workflow**.  
It is developed in Python using only **in-memory data structures** (no database) and verified using the `unittest` framework.

The project strictly follows:
- Sprint-based development
- Feature branching with Git
- Unit testing in every sprint
- No direct commits to `main`
- Version tagging after each sprint

---

## 🛠️ Technology Stack

- Programming Language: Python  
- Testing Framework: unittest  
- Version Control: Git  
- Storage: In-memory (no database)

---

## 📁 Project Structure

library-se/
│
├── src/
│ └── library.py
│
├── tests/
│ └── test_library.py
│
├── docs/
│ ├── TRACEABILITY.md
│ └── USER_STORIES.md
│
├── README.md
└── .gitignore

## 🚀 Features by Sprint

### Sprint 1 – Book Registration (`v0.1`)
- Add books with ID, Title, and Author
- Prevent duplicate Book IDs

### Sprint 2 – Borrow & Return (`v0.2`)
- Borrow a book
- Return a book
- Prevent borrowing an already borrowed book

### Sprint 3 – Library Report (`v0.3`)
- Generate a full library report containing:
  - Book ID
  - Title
  - Author
  - Status (Available / Borrowed)

---

## 🧪 Running Tests

From the project root:

```bash
python -m unittest discover -s tests
```

## Git Workflow Used

git checkout -b feature/sprint-X
# implement code + tests
python -m unittest discover -s tests
git commit -m "Sprint X: <feature>"
git checkout main
git merge feature/sprint-X
git tag v0.X