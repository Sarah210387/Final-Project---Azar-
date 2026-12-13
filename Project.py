"""
FinTrack — Personal Budget & Expense Tracker
CMPSC 131 Final Project — Starter Code
Fill in the TODOs. Do not import the csv module — parse lines yourself
with string methods, per the spec.
"""
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
"Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
class Transaction:
    """Represents a single financial transaction."""
    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date # "MM/DD/YYYY"
        self.description = description
        self.category = category
        self.amount = amount
    def to_line(self) -> str:
        return f"{self.date},{self.description},{self.category},{self.amount}" 
    def __str__(self) -> str:
        return f"Date: {self.date}, Description: {self.description}, Category: {self.category}, Amount: ${self.amount}"
class BudgetTracker:
    def __init__(self):
        self.transactions = [] # list of Transaction objects
        self.budget_limits = {} # category (str) -> monthly limit (float)
# ---------- Loading data ----------
    def load_from_file(self, filename: str) -> None:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line !="":
                    parts = line.split(",")
                    date = parts[0]
                    description = parts[1]
                    category = parts[2]
                    amount = float(parts[3])
                    t = Transaction(date,description, category, amount)
                    self.transactions.append(t)

    def add_transaction(self, date: str, description: str, category: str, amount:
    float) -> None:
        t = Transaction(date,description, category, amount)
        self.transactions.append(t)
    # ---------- Category summary (dictionaries) ----------
    def category_totals(self) -> dict:
        totals = {}
        for transaction in self.transactions:
            if transaction.category in totals:
                totals[transaction.category] += transaction.amount
            else:
                totals[transaction.category] = transaction.amount
        return totals
    def set_budget_limit(self, category: str, limit: float) -> None:
        self.budget_limits[category] = limit
    def print_category_summary(self) -> None:
        totals = self.category_totals()
        for category in totals:
            total = totals[category]
            spent = total * (-1)  #Convert negative expense to positive for comparison
            if category in self.budget_limits:
                limit = self.budget_limits[category]
                if spent > limit:
                    print(f"category: {category} total: ${total} limit: ${limit},overbudget!")
                else: 
                    print(f"category: {category} total: ${total} limit: ${limit}")
            else:
                print(f"{category} ${total}")
    # ---------- Monthly matrix (2D lists) ----------
    def build_monthly_matrix(self) -> tuple:
    # Gather each unique category once and sort alphabetically for the table rows
        categories = []
        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)
        categories.sort()

        # Initialize a 2D list of zeros (1 row per category, 12 columns for Jan-Dec)
        matrix = []
        for category in categories:
            row = []
            for i in range(12):
                row.append(0.0)
            matrix.append(row)

        # Populate each cell by matching the transaction's category row and month column
        for transaction in self.transactions:
            row_index = categories.index(transaction.category)
            date_parts = transaction.date.split("/")
            month = int(date_parts[0])
            col_index = month - 1  # Convert 1-based month (1-12) to 0-based list index (0-11)
            matrix[row_index][col_index] += transaction.amount

        return categories, matrix

    def print_monthly_matrix(self) -> None:
        categories, matrix = self.build_monthly_matrix()
    # Make the top row with all the month names
        header = "Category   "
        for month in MONTHS:
            header = header + month + "   "
        print(header)
    # Print each category and its 12 monthly numbers
        for i in range(len(categories)):
            line = categories[i] + "   "
            for j in range(12):
                line = line + str(matrix[i][j]) + "   "
            print(line)
    # ---------- Two-pointer refund matching ----------
    def find_refund_matches(self) -> list:
    # Helper function so sorted() knows to sort by transaction amount
        def get_amount(transaction: Transaction) -> float:
            return transaction.amount
    # Make a sorted copy from biggest expense to biggest refund
        sorted_copy = sorted(self.transactions, key=get_amount)
        matches = []
        left = 0
        right = len(sorted_copy) - 1
    # Move both pointers inward until they meet
        while left < right:
            total = sorted_copy[left].amount + sorted_copy[right].amount
            if abs(total) < 0.01:
                pair = (sorted_copy[left], sorted_copy[right])
                matches.append(pair)
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
        return matches
    # ---------- Recursive binary search by date ----------
    def find_transactions_by_date(self, target_date: str) -> list:
        def search(transactions: list) -> list:
            # Base case: stop when the list is empty
            if len(transactions) == 0:
                return []
            # Recursive call on the rest of the list (everything after the first item)
            matches = search(transactions[1:])
            # Check the first item in the current list
            if transactions[0].date == target_date:
                return [transactions[0]] + matches
            else:
                return matches
        # On the very first call, start with the full list of transactions
        return search(self.transactions)
    # ---------- Export / save / load ----------
    def export_report(self, filename: str) -> None:
        file = open(filename, "w")
        file.write("FinTrack Financial Report\n\n")
    # Write each category total and budget status
        file.write("Category Summary\n")
        totals = self.category_totals()
        for category in totals:
            total = totals[category]
            spent = total * -1  # Convert negative expense to positive for comparison
            if category in self.budget_limits:
                limit = self.budget_limits[category]
                if spent > limit:
                    file.write(f"{category}: ${total} (Limit: ${limit}) OVER BUDGET\n")
                else:
                        file.write(f"{category}: ${total} (Limit: ${limit})\n")
            else:
                file.write(f"{category}: ${total}\n")
        # Write all transactions
        file.write("\nAll Transactions\n")
        for transaction in self.transactions:
            file.write(str(transaction) + "\n")
        # Write any refund matches found
        file.write("\nRefund Matches\n")
        matches = self.find_refund_matches()
        if len(matches) == 0:
            file.write("No refund matches found.\n")
        else:
            for pair in matches:
                file.write(f"Purchase: {pair[0]}  Refund: {pair[1]}\n")

        file.close()

    def save_session(self, filename: str) -> None:
        file = open(filename, "w")
    # Save each budget limit first (if your file format stores limits at the top)
        for category in self.budget_limits:
            limit = self.budget_limits[category]
            file.write(f"LIMIT,{category},{limit}\n")
    # Save each transaction using the Transaction.to_line() helper method
        for transaction in self.transactions:
            file.write(transaction.to_line() + "\n")
        file.close()

    def load_session(self, filename: str) -> None:
        file = open(filename, "r")
    # Clear any old data before loading the saved session
        self.transactions = []
        self.budget_limits = {}
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split(",")
    # Check if this line is a saved budget limit or a transaction
                if parts[0] == "LIMIT":
                    category = parts[1]
                    limit = float(parts[2])
                    self.budget_limits[category] = limit
                else:
    # Unpack the transaction fields
                    date = parts[0]
                    description = parts[1]
                    category = parts[2]
                    amount = float(parts[3])
                    transaction = Transaction(date, description, category, amount)
                    self.transactions.append(transaction)
        file.close()
def get_valid_amount(prompt: str) -> float:
    valid_chars = "0123456789."
    while True:
        user_input = input(prompt).strip()
        check = user_input
# Remove a minus sign at the front if there is one
        if len(check) > 0 and check[0] == "-":
            check = check[1:]
# Check every character to make sure it is a digit or a decimal point
        has_bad_char = False
        for ch in check:
            if ch not in valid_chars:
                has_bad_char = True
# Make sure there are no bad characters, at most 1 dot, and at least 1 digit
        if not has_bad_char and check.count(".") <= 1 and len(check) > check.count("."):
            return float(user_input)

        print("Invalid amount. Please enter a different number.")
def main() -> None:
    tracker = BudgetTracker()
    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")
        choice = input("Choose an option: ").strip()
# TODO: dispatch to the right method based on `choice`
        if choice == "1":
            filename = input("Enter transactions filename: ").strip()
            tracker.load_from_file(filename)
            print("Transactions loaded.")

        elif choice == "2":
            if len(tracker.transactions) == 0:
                print("No transactions loaded yet.")
            else:
                for tx in tracker.transactions:
                    print(tx)

        elif choice == "3":
            date = input("Enter date (MM/DD/YYYY): ").strip()
            description = input("Enter description: ").strip()
            category = input("Enter category: ").strip()
            amount = get_valid_amount("Enter amount (negative for expense, positive for refund): ")
            tracker.add_transaction(date,description,category,amount)
            print("Transaction added.")

        elif choice == "4":
            tracker.print_category_summary()

        elif choice == "5":
            tracker.print_monthly_matrix()

        elif choice == "6":
            category = input("Enter category: ").strip()
            limit = get_valid_amount("Enter monthly budget limit: ")
            tracker.set_budget_limit(category, limit)
            print("Budget limit saved.")

        elif choice == "7":
            matches = tracker.find_refund_matches()
            if len(matches) == 0:
                print("No refund matches found.")
            else:
                for pair in matches:
                    print(f"Purchase: {pair[0]}  Refund: {pair[1]}")

        elif choice == "8":
            target_date = input("Enter date to search (MM/DD/YYYY): ").strip()
            results = tracker.find_transactions_by_date(target_date)
            if len(results) == 0:
                print("No transactions found on that date.")
            else:
                for tx in results:
                    print(tx)

        elif choice == "9":
            filename = input("Enter report filename (example: report.txt): ").strip()
            tracker.export_report(filename)
            print("Report exported.")

        elif choice == "10":
            filename = input("Enter session filename to save (example: session.txt): ").strip()
            tracker.save_session(filename)
            print("Session saved.")

        elif choice == "11":
            filename = input("Enter session filename to load (example: session.txt): ").strip()
            tracker.load_session(filename)
            print("Session loaded.")

        elif choice == "12":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 12.")


if __name__ == "__main__":
    main()
