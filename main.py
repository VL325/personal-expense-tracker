import os
import json
expenses=[]
if os.path.exists("Expenses.txt"):
     with open("Expenses.txt","r") as f:
        if f.read().strip():
               f.seek(0)
               expenses=json.load(f)
while True:
    try:
        menu=int(input("1.Add new expense \n2.View all expenses\n3.View all expenses by category\n4.Calculate total expenses \n5.View monthly summary\n6.save your expenses\n7.Exit\n"))
    except ValueError:
        print("enter valid input number")
        continue
    match menu:
        case 1:
            name=input('Enter expense name:').strip()
            while not name:
                 print("Expense name cannot be empty")
                 name=input("Enter expense name: ").strip()

            valid_=False
            while valid_==False:
             try:
                  amount=int(input('enter amount:'))
                  if (amount<=0) :
                    valid_=False
                    raise ValueError
                  else:
                      valid_=True
             except ValueError as e:
                 print('Invalid amount.Please enter a positive integer amount')
                 valid_=False

            category=input('enter category: ').strip()
            while not category:
               print("Category name cannot be empty")
               category=input("Enter category name: ").strip()
                 
        

            valid=False
            while valid==False:
              date=input('Enter the date:(YYYY/MM/DD)')
              date_=date.split('/')

           
              try:
                        if len(date_)!=3:
                                raise ValueError("Enter a year,month and day")
                        elif not date_[0].isdigit() or len(date_[0])!=4 or (int(date_[0])<=0) :
                                raise ValueError("Enter a integer positive year")
                        elif not date_[1].isdigit() or not 0<(int(date_[1]))<13:
                                raise ValueError ("Enter month between 1-12")
                        elif not date_[2].isdigit():
                                raise ValueError ("Enter a positive number for day")
                        elif int(date_[1]) in [1,3,5,7,8,10,12]:
                                if not (0<int(date_[2])<32) :
                                    raise ValueError("invalid day")
                        elif int(date_[1]) in(4,6,9,11):
                                if not (0<int(date_[2])<31):
                                     raise ValueError("invalid day")
                        elif (int(date_[0])%400==0 or(int(date_[0])% 4 == 0 and int(date_[0]) % 100 != 0)) and (int(date_[1])==2) and not 0<int(date_[2])<30:
                               raise ValueError("enter valid day for leap year")
                        elif not (int(date_[0])%400==0 or(int(date_[0])% 4 == 0 and int(date_[0]) % 100 != 0)) and (int(date_[1])==2) and not 0<int(date_[2])<29:
                                raise ValueError("Enter a day between 1-28 for february")
                        valid=True
              except ValueError as e:
                            print(e)
            
            expense={
                "name":name,
                "amount":amount,
                "category":category,
                "date":date
            }
            expenses.append(expense)
            print("expense added successfully \n")
        case 2:
         if expenses:
            for x in expenses:
                for key,value in x.items():
                    print(key ,":" ,value)
                print("----------------")
    
         else:
                    print("No items in expense to view")
                   
        case 3:
         cate=input("Enter the category you want to see: ")
         if expenses:
          for y in expenses:
           for key,value in y.items():
                                 if cate==value and "category"==key:
                                     for key,value in y.items():
                                      print(key,":",value)
                                     print()
                                      
                
         print("----------------")
        case 4:
            total=0
            for z in expenses:
                total=total+z['amount']

            print("total expense= ",total)
        case 5:
            month=input("enter the date(YYYY/MM)")
            found=False
            valid=True
            usermonth=month.split('/')
            try:
                if len(usermonth)!=2:
                     raise ValueError("Invalid date format")
                elif not usermonth[0].isdigit():
                     raise ValueError("The year you entered is not an integer\n")
                elif  len(usermonth[0])!=4:
                     raise ValueError("The year you entered is invalid\n")
                elif not usermonth[1].isdigit():
                     raise ValueError("The month you entered is not an integer\n")                
                elif not (0<int(usermonth[1])<13):
                     raise ValueError("The month you entered is not between 1-12 months\n")
            except ValueError as e:
                 print(e)
                 valid=False
            if valid:       
                for x in expenses:
                 abovemonth=x['date'].split('/')
                 if usermonth[0]==abovemonth[0] and usermonth[1]==abovemonth[1]:
                      print(x)
                      found=True
                if found==False:
                  print("the month you entered is not found\n")
                  
        case 6:
            with open("Expenses.txt",'w') as f:
                 json.dump(expenses,f)
            print("Expenses saved successfully\n")
        case 7:
            with open("Expenses.txt","w") as f:
                 json.dump(expenses,f)
            print("thank you for using expense tracker")
            break
        case _:
            print("invalid choice")
