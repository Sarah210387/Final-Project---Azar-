FinTrack — Personal Budget & Expense Tracker

Created by: Sarah Azar
Course: CMPSC 131

Load and View Transactions (Options 1 and 2): Reads transaction records from a text file into Transaction objects inside the BudgetTracker class and prints the full list on screen.

Add New Transactions (Option 3): Prompts the user to enter a date, dollar amount, category, and description to add a new transaction to the tracker.

Category Summary and Over-Budget Alerts (Options 4 and 6): Totals spending across all categories (Income, Groceries, Rent, Utilities, Dining, Entertainment, Transport, and Shopping) and flags any category that goes over its monthly budget limit.

12-Month Spending Matrix (Option 5): Displays a 12-month spending table organized by category from January through December.

Two-Pointer Refund Matcher (Option 7): Sorts transactions by amount and uses a two-pointer scan to pair matching purchases and refunds.

Recursive Date Search (Option 8): Uses a recursive helper function inside find_transactions_by_date to return all transactions that match a target date.

Export Report and Save/Load Session (Options 9, 10, and 11): Exports a formatted text report to report.txt and saves or reloads both transactions and budget limits using session.txt.

How to Run

1. Make sure to keep Project.py and transactions.txt in the same folder.
2. Run Project.py.
3. Choose Option 1 from the menu and enter transactions.txt to load the data.

Menu Commands

1. Load transactions from file: Prompts for a filename and loads the transaction records.
2. View all transactions: Prints every loaded transaction.
3. Add a new transaction: Prompts for date, amount, category, and description.
4. Category summary: Displays total spending per category and flags categories that exceed their budget limit.
5. Monthly spending matrix: Displays the 12-month spending table across all categories.
6. Set a budget limit: Prompts for a category name and a positive monthly dollar limit.
7. Find refund/purchase matches: Scans transactions and prints matching purchase and refund pairs.
8. Search for a transaction by date: Prompts for a date and recursively finds all matching transactions.
9. Export report to file: Writes a summary report to a text file.
10. Save session: Saves current transactions and budget limits to a session file.
11. Load session: Reloads saved transactions and budget limits from a session file.
12. Quit: Exits the program.

Data File Format

The input file transactions.txt stores one transaction per line using four pipe-separated fields in the format MM/DD/YYYY|Amount|Category|Description.

The date must be written as MM/DD/YYYY. Negative numbers represent expenses and positive numbers represent income or refunds. The category is the exact category name, and the description is a short note about the transaction.

Demo Screenshots

All sequential demo screenshots covering loading transactions, setting an over-budget limit, viewing the 12-month spending matrix, matching refunds, searching by date, and saving/reloading a session are saved in demo screenshots.pdf (see Files in Repositories)

Known Issues and Limitations

Case-Sensitive Category Names: Category names must match exact capitalization when setting a budget limit (for example, Groceries instead of groceries).

Strict Date Formatting: Dates must be entered in MM/DD/YYYY format with leading zeros so the monthly matrix and date search match properly.

Single-Year Monthly Table: The 12-month matrix groups transactions by calendar month without separating different years if a file spans more than one year.

Exact Refund Amounts Only: The refund matcher pairs transactions with identical dollar amounts, so partial refunds are not matched automatically.
