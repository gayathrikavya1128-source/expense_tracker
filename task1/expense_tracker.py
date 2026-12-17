class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.count = 0
        self.load_expenses()
    def add_expense(self):
        self.count += 1
        id = "E00" + str(self.count)
        date = input("Enter date: ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        note = input("Enter note: ")

        expense = [id, date, category, amount, note]
        self.expenses.append(expense)
        self.save_expenses()
        print("Expense added successfully!")
        print("ID:", id)
        self.check_limit(category)

    def save_expenses(self):
        with open("expenses.txt","w") as file:
            for expense in self.expenses:
                file.write(str(expense)+"\n")
        print("expenses saved successfully!")

    def load_expenses(self):
        try:
            with open("expenses.txt","r") as file:
                for line in file:
                    expense=eval(line)
                    self.expenses.append(expense)
            self.count=len(self.expenses)
        except FileNotFoundError:
            print("no previous expenses found.")

    def monthly_total(self):
        month=input("enter month (MM): ")
        year=input("enter year (YYYY): ")

        total=0
        for expense in self.expenses:
            date=expense[1]
            expense_month=date[3:5]
            expense_year=date[6:10]

            if(expense_month==month and expense_year==year):
                total=total+expense[3]
        print("Monthly Total: Rs.",total)
    def category_breakdown(self):
        categories=["Food","Travel","Books","Fees","other"]
        total=0
        for expense in self.expenses:
            total=total+expense[3]
        for category in categories:
            amount=0
            for expense in self.expenses:
                if expense[2]==category:
                    amount+=expense[3]

            if total>0:
                percentage=(amount/total)*100
            else:
                percentsge=0
            bars=int(percentage/5)
            print("\n", category)
            print("Amount: Rs.", amount)
            print("Percentage:", round(percentage, 2), "%")
            print("#" * bars)
    def monthly_analysis(self):
        month=input("enter month(MM): ")
        year=input("enter year (YYYY): ")
        monthly_expenses=[]
        for expense in self.expenses:
            date=expense[1]
            if date[3:5]==month and date[6:10]==year:
                monthly_expenses.append(expense)
        if len(monthly_expenses)==0:
            print("No expenses found for this month.")
            return

        highest=monthly_expenses[0]
        total=0
        days=[]
        for expense in monthly_expenses:
            total+=expense[3]
        if expense[3]>highest[3]:
            highest=expense
        day = expense[1][:2]

        if day not in days:
            days.append(day)

    average =total/len(days)

    print("\nHighest Expense:")
    print("Category:", highest[2])
    print("Amount: Rs.", highest[3])
    print("Note:", highest[4])

    print("\nAverage Daily Spending: Rs.", round(average, 2))

    def set_limit(self):
        category=input("Enter category: ")
        limit=float(input("Enter spending limit: "))

        with open("limits.txt","a") as file:
            file.write(category+","+str(limit)+"\n")
        print("Spending limit saved successfully!")

    def check_limit(self,category):
        limit=0
        try: 
            with open("limits.txt","r") as file:
                for line in file:
                    data=line.strip().split(",")
                    if data[0]==category:
                        limit=float(data[1])
        except FileNotFoundError:
            return
        total=0
        for expense in self.expenses:
            if expense[2]==category:
                total+=expense[3]
        if limit>0 and total>limit:
            print("warning! spending limit exceed",category)
            print("limit: ",limit)
            print("spent",total)

    def edit_expense(self):
        expense_id=input("Enter expense to edit: ")
        for expense in self.expenses:
            if expense[0]==expense_id:
                expense[1]=input("enter new date: ")
                expense[2]=input("enter new category: ")
                expense[3]=float(input("enter new amount: "))
                expense[4]=input("enter new note: ")

                self.save_expenses()
                print("expense updated successfully!")
                return
        print("expense ID not found.")

    def delete_expense(self):
        expense_id=input("enter expense ID to delete: ")
        for expense in self.expenses:
            if expense[0]==expense_id:
                self.expenses.remove(expense)
                self.save_expenses()
                print("Express deleted successfully!")
                return
        print("Expense ID not found.")

    def filter_by_date(self):
        start_date=input("enter start date (DD-MM-YYYY): ")
        end_date=input("enter end date (DD-MM-YYYY): ")
        found=False
        for expense in self.expenses:
            expense_date=expense[1]
            if start_date<=expense_date<=end_date:
                print(expense)
                found=True
        if found==False:
            print("No expenses found.")
obj = ExpenseTracker()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Exit")
    print("4. Monthly Total")
    print("5.Category-wise Breakdown")
    print("6. Monthly Analysis")
    print("7. Set Category Spending Limit")
    print("8. Edit Expense")
    print("9. Delete Expense")
    print("10. Filter Expenses by Date")
    choice = input("Enter your choice: ")
    if choice == "1":
        obj.add_expense()
    elif choice == "2":
        for expense in obj.expenses:
            print(expense)
    elif choice == "3":
        print("Thank you!")
        break
    elif choice=="4":
        obj.monthly_total()
    elif choice=="5":
        obj.category_breakdown()
    elif choice == "6":
        obj.monthly_analysis()
    elif choice=="7":
        obj.set_limit()
    elif choice=="8":
        obj.edit_expense()
    elif choice=="9":
        obj.delete_expense()
    elif choice=="10":
        obj.filter_by_date()
    else:
        print("Invalid choice!")


