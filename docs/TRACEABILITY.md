## Sprint 1 – Book Registration

| Requirement                          | Implementation            | Test Case                                  |
|-------------------------------------|---------------------------|---------------------------------------------|
| Add a book                          | Library.add_book          | test_successful_book_addition               |
| Reject duplicate Book IDs           | Library.add_book (error)  | test_duplicate_book_addition_raises_error   |

## Sprint 2 – Borrow and Return Book

| Requirement                                | Implementation           | Test Case                                      |
|-------------------------------------------|--------------------------|-----------------------------------------------|
| Borrow an available book                  | Library.borrow_book      | test_borrow_available_book                    |
| Borrowing an unavailable book raises error| Library.borrow_book      | test_borrow_unavailable_book_raises_error     |
| Return a book                             | Library.return_book      | test_return_book_updates_status               |
