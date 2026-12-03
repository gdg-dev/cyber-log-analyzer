#This is my project to track the expenses of the user. 
from datetime import datetime
import json
import math
import os



date_format = "%d/%m/%Y"

def _default_data():
    return {'expenses':[], 'budget': 0.0}

def _create_default(file_name):
    create_data_file([], 0.0, file_name)
    return _default_data()


def load_data(file_name="expenses_data.json"):
    #this function loads the data from the json file and returns it to the expenses variable
    
    
    try:
        with open(file_name, "r") as file:
            content = file.read()
            
            striped_content = content.strip()

            if not striped_content:  #no data neither empty data like ""
                print("empty_file")
                return _create_default(file_name)
                
                
                
            else:
                data = json.loads(content)
                print(data)
                
                
                

    except json.JSONDecodeError as e :
        raise SystemExit(f"Error the file has wrong format stoping program... {e}")
        
    
    except FileNotFoundError:
        print("Error the file wanted is not found. -creating a new file...")
        return _create_default(file_name)
        
        
    else:
        
        
        if not validate_json_data(data):
            raise ValueError("the file has invalid data")
        return data
        



def create_data_file(data, budget_num, file_name="expenses_data.json"):

    final_data = {"expenses":data, "budget":budget_num}
    with open(file_name, "w") as file:
        json.dump(final_data, file, indent=4)




def validate_json_data(data):
    #this function validates the data from the json file to make sure it is correct and not missing any key
    required_keys = ["activity", "value", "category", "date"]
    error_mesages_total = {"Budget": {"Budget errors": []}, "Expenses":{"Expense errors": []}}

    if not isinstance(data, dict):
        print("The data structure is wrong , it isnt a dictionary")
        return False
    
    if "expenses" not in data:
        print("there is no expenses")
        return False
    
    if "budget" not in data:
        print("ther is no budget in data")
        return False
    
    
    if not isinstance(data['expenses'], list):
        print("the sturcture is not a list")
        return False
    
    
    for index, expense in enumerate(data["expenses"], start=1):
        expense_error = {"expense":index, "errors":[]}
        



        
        #assert isinstance(expense, dict), "Each expense must be a dictionary"
        if not isinstance(expense, dict): 
            print("Not a dictionary")
            return False
        
        #assert any(key  in expense for key in required_keys), "Missing keys in expense data"
        for key in required_keys:
            if key not in expense:
                expense_error["errors"].append(f" Missing {key}")
        
        try:
            
            if not isinstance(expense['activity'], str):
                expense_error["errors"].append("The activity isn't a string")
            else:
                strip_activity = expense['activity'].strip()

                if not strip_activity:
                    expense_error["errors"].append("The activity is empty")

        except KeyError:
            pass

        try:
            if not isinstance(expense['category'], str):
                expense_error["errors"].append("The category isn't a string")

            else:
                strip_category  = expense['category'].strip()

                if not strip_category:
                    expense_error["errors"].append("The category is empty")

        except KeyError:
            pass
        

        
        try:

            if isinstance(expense['value'], bool) or not isinstance(expense['value'], (int, float)):
                expense_error["errors"].append("the value isn't a float or integer")
            
            elif not math.isfinite(expense['value']) :
                expense_error["errors"].append("The value number is not finite")
            
            elif expense['value'] < 0:
                expense_error["errors"].append("The value cannot be negative")

        except KeyError:
            pass

        try:
            if not isinstance(expense['date'], str):
                expense_error["errors"].append("The date is not a string")
                

            
            else:       
                #assert datetime.strptime(expense['date'] , date_format), "The date is not in the correct format"
                datetime.strptime(expense['date'] , date_format)
                

                
          

        except KeyError:
            pass

        except ValueError:
            expense_error["errors"].append("The date is not correct")

        

        
        if expense_error["errors"]:
            error_mesages_total["Expenses"]["Expense errors"].append(expense_error)
        
        
            

    try:

        if isinstance(data['budget'], bool) or not isinstance(data['budget'], (int, float)) :
            error_mesages_total["Budget"]["Budget errors"].append("The Budget is not a number")
        
        elif not math.isfinite(data["budget"]):
            error_mesages_total["Budget"]["Budget errors"].append("The Budget is not finite")
        
        elif  data['budget'] < 0 :
            error_mesages_total["Budget"]["Budget errors"].append("The Budget cannot be negative")

    except KeyError:
        pass

    if error_mesages_total["Budget"]["Budget errors"] or error_mesages_total["Expenses"]["Expense errors"]:
        
        for i in error_mesages_total:
            #for error in i:
            for errors in error_mesages_total[i].values():
                print(errors)

        return False

        
    return True

class InvalidDate(Exception):
    """This error just refers to the valid dates (1-12) """


class InvalidCategory(Exception):
    """This error is created to the invalid categories"""


def add_expense(activity, value, category):
    #this function add's a expense to expenses with a activity and a value given
    date = datetime.now()

    expenses.append({"activity": activity, "value": value, "category": category, "date": date.strftime(date_format)})   #<-- does not need to return because append already returns None

def show_expenses(filtered_expenses_dict):

    #this function shows the expenses from the given dictionary
    for i in filtered_expenses_dict:
        print(f"{i['activity']} --> €{i['value']:.2f}[{i['category'].lower()}] {i['date']}")
    
        
def set_budget(value):
    #this function changes the value 
    return value



def calculate_total(filtered_expenses_dict, actual_budget):
    #this function calculates the money spent and remaing from the user and also calls the show_expenses function to show only the expenses of the month choosen
    total_spent = 0
    
    for i in filtered_expenses_dict:
        
        total_spent += i['value']

    remaining = actual_budget - total_spent
    return total_spent, remaining

def filter_expenses(given_month, given_year, category):
        #this function filters the expenses by mont and/or category
        filtered_expenses = []

        date_formate = "%d/%m/%Y"
        for expense in expenses:
            date_int = datetime.strptime(expense['date'], date_formate)
            month = date_int.month
            year = date_int.year


            if not given_month or given_month == str(month):
               pass

            else:
                continue  #since the given month is wrong we can just ignore it
        
            if not given_year or given_year == str(year):
                pass

            else:
                continue    

            if not category or category == expense['category']:
                pass
                    

            else:
                continue

            
           
                

           
            filtered_expenses.append(expense)
        return filtered_expenses
            


def menu(budget_now):
    #this function works as a menu for the user
   
    print(f"""
--Menu--

1- Add Expenses;
2- Show Expenses;
3- Show Category;
4- Set Budget;
5- Show Budget;
6- Exit
""")

    #print(f"Current budget: €{budget_now:.2f}")
   
    user_answar = input("what is your choice: ")

    if user_answar == "1":
        try:

            activity = input("\nType the activity of your expense: ").lower()
            value = float(input("\nType the value of your expense: "))
            category = input("\nType the category of your expense: ").lower()
            add_expense(activity, value, category)
            create_data_file(expenses, budget_now)
            return budget_now

        except ValueError as e:
            print(f"\nError: [{e}] try again later")
            


    elif user_answar == "2":
        valid_dates = ["1","2","3","4","5","6","7","8","9","10","11","12", ""]
        try:
            given_date = input("\nInsert the number of the month wanted from 1 to 12. (if you want all expanses just press enter with no text): ")
            given_year = input("\nInsert the year wanted (if you want all years just press (enter with no text)). ")
            if not given_date in valid_dates:
                raise InvalidDate

            

        except InvalidDate:
            print("\nThe date given is not correct please try something from 1-12")

        else:
            expenses_by_date = filter_expenses(given_date,given_year,  "")
            spent, remaining = calculate_total(expenses_by_date, budget_now)
            show_expenses(expenses_by_date)
            

                
            if spent == 0:
                print("\nNo expenses")


            elif spent > budget_now:
                print("\nYou have exceeded the budget! Be carefull")

            print(f"\nTotal spent [€{spent:.2f}]") 
            return budget_now

        
    elif user_answar == "3":
        valid_category = []
        for i in expenses:
            valid_category.append(i['category'])

        try:

            category = input("\nType the category of your expense: ").lower()
            if category not in valid_category:
                raise InvalidCategory
            
        except InvalidCategory:
            print("\nThe given category is incorrect please try again later")

        else:
            expenses_by_category = filter_expenses("","", category)
            spent, remaining = calculate_total(expenses_by_category, budget_now)
            show_expenses(expenses_by_category)
            print(f"\nTotal spent ->€{spent:.2f},Remaining €{remaining:.2f}")
            return budget_now

    elif user_answar == "4":
        try:
            budget_given = float(input("\nWhat is the new budget: "))
            

        except ValueError as e:
            print(f"Error: [{e}] please try again later")
        else:    
            budget_now = set_budget(budget_given)
            print(budget_now)
            
            create_data_file(expenses, budget_now)
            return budget_now
            
            
        
    elif user_answar == "5":
        print(budget_now)
        spent , remaining = calculate_total(expenses, budget_now)
        print(f"\nTotal budget: {budget_now:.2f}") 
        print(f"Total spent: {spent:.2f}")
        print(f"Total remaining: {remaining:.2f}")
        return budget_now
        
    elif user_answar == "6":
        
        exit()

    else:
        print("Invalid choice please try a number from 1 to 6")








if __name__ == "__main__":

    expenses_dict = load_data()
    
    
    expenses = expenses_dict["expenses"]
    budget_now = float(expenses_dict["budget"])
    #print(budget_now)
    #print(type(budget_now))
    #print(expenses)
    
    #final_data = {"expenses": expenses, "budget":budget}
    #create_data_file(final_data)
    new_budget = budget_now
   
    while True:
        #print(new_budget)
        new_budget = menu(new_budget)
        


