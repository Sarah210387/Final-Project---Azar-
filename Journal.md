Entry 1 : November 22 and 23, 2026: Reviewing Old CQs for File Parsing

•	Challenge / Bug: Since we can't import the "csv" module, I wasn't sure how to read "transactions.txt" cleanly and kept crashing on blank lines at the end of the file with an "IndexError".
•	What I Tried & Learned: I looked back at our earlier CMPSC 131 CQs (especially the file-parsing ones) to refresh how "open()", ".strip()", and ".split(",")" work together.
•	Resolution: Added ".strip()" before checking "if line != "":", split on ",", and converted the amount to a float.

Entry 2 : November 25, 2026: Only the Last Transaction Was Loading

•	Challenge / Bug: When testing "load_from_file", it was only saving the very last transaction in the file instead of the whole list.
•	What I Tried & Learned: I printed the list length after loading and checked my indentation. My "if line != "":" block was lined up with the "for" loop instead of inside it, so Python looped to the end and only ran it once.
•	Resolution: Indented the "if" block inside the "for" loop so every line gets turned into a "Transaction" object and appended.

Entry 3 : November 26, 2026: Negative Expenses vs. Positive Budget Limits

•	Challenge / Bug: In "print_category_summary", categories where I spent over the limit weren't getting flagged as over budget.
•	What I Tried & Learned: I printed out "total" and "limit" together and saw that expenses are stored as negative numbers while limits are positive, so comparing "-145.50 > 100.0" was always False.
•	Resolution: Kept "total" negative in "category_totals()" and used "spent = total * (-1)" when checking against the budget limit.

Entry 4 : November 29, 2026: Setting Up the 2D Monthly Matrix

•	Challenge / Bug: In "build_monthly_matrix", I needed sorted unique categories as rows and 12 columns for the months without rows sharing references.
•	What I Tried & Learned: Instead of multiplying a list, I used a loop to append twelve "0.0" values for each category row and sorted the unique category names first.
•	Resolution: Built each row separately in a loop and matched rows using "categories.index(transaction.category)".

Entry 5 : November 30, 2026: Fixing Month Index Out of Range in the Matrix

•	Challenge / Bug: December transactions threw an "IndexError" when filling the monthly matrix.
•	What I Tried & Learned: Splitting "MM/DD/YYYY" gave month numbers "1" through "12", so month "12" went past the last column index ("11").
•	Resolution: Changed the column index to "month - 1" so January is 0 and December is 11.

Entry 6 : December 1, 2026: Sorting Transactions for Two-Pointer Refund Matching

•	Challenge / Bug: For "find_refund_matches", I needed transactions sorted by amount without changing the original order of "self.transactions".
•	What I Tried & Learned: Using ".sort()" directly messed up the display order in Option 2, so I looked up how "sorted()" works with a custom key function.
•	Resolution: Wrote a small "get_amount(transaction)" helper and passed it to "sorted(self.transactions, key=get_amount)" to get a sorted copy.

Entry 7 : December 3-6, 2026: Two-Pointer Matching Logic and Recursive Date Search

•	Challenge / Bug: I needed to pair matching purchases and refunds with two pointers and also write "find_transactions_by_date" recursively without changing the starter parameters.
•	What I Tried & Learned: Using "abs(total) < 0.01" avoided float rounding issues when checking if a purchase and refund canceled out. For recursion, an inner helper slicing "transactions[1:]" avoided adding extra parameters to the main method.
•	Resolution: Finished the two-pointer loop and added an inner recursive "search(transactions)" helper inside "find_transactions_by_date".

Entry 8 : December 7-11, 2026: Fixing Class Indentation and Testing "main()"

•	Challenge / Bug: Running Option 1 in "main()" crashed with "AttributeError: 'BudgetTracker' object has no attribute 'load_from_file'".
•	What I Tried & Learned: Most of the methods below "init" had lost their 4-space indentation inside "BudgetTracker", so Python treated them as standalone functions. I also noticed "file.close()" in "export_report" was accidentally inside the loop.
•	Resolution: Re-indented all "BudgetTracker" methods properly, moved "file.close()" outside the loop, fixed "add_transaction" in Option 3, and tested all 12 menu options.

