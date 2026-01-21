
---

## 🧑‍💼 `docs/USER_STORIES.md`

```md
# User Stories – Library Book Management System

## Sprint 1 – Book Registration

**US-1:**  
_As a librarian, I want to add a new book with an ID, title, and author so that it can be managed by the system._

**Acceptance Criteria:**
- A book can be added with Book ID, Title, and Author
- The book is stored in memory

---

**US-2:**  
_As a librarian, I want the system to prevent duplicate Book IDs so that every book remains uniquely identifiable._

**Acceptance Criteria:**
- Adding a book with an existing Book ID raises an error
- The existing book is not overwritten

---

## Sprint 2 – Borrow and Return

**US-3:**  
_As a user, I want to borrow an available book so that I can take it from the library._

**Acceptance Criteria:**
- A book’s status changes to “Borrowed” when borrowed
- Only available books can be borrowed

---

**US-4:**  
_As a user, I want the system to stop me from borrowing an already borrowed book so that borrowing rules are enforced._

**Acceptance Criteria:**
- Borrowing a borrowed book raises an error

---

**US-5:**  
_As a user, I want to return a borrowed book so that it becomes available again._

**Acceptance Criteria:**
- Returning a book sets its status to “Available”

---

## Sprint 3 – Library Report

**US-6:**  
_As a librarian, I want to generate a library report so that I can view the status of all books._

**Acceptance Criteria:**
- The report contains a header
- Each book entry includes:
  - Book ID
  - Title
  - Author
  - Status (Available / Borrowed)
