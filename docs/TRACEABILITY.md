## Sprint 1 – Book Registration

| Requirement                          | Implementation            | Test Case                                  |
|-------------------------------------|---------------------------|---------------------------------------------|
| Add a book                          | Library.add_book          | test_successful_book_addition               |
| Reject duplicate Book IDs           | Library.add_book (error)  | test_duplicate_book_addition_raises_error   |
