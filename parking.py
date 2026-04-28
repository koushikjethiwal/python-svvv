#Wap you own a parking lot you have a different pricing for diff no of hours you need to hire a developer to calculate the total bill with the help of a prog…For the first 2 hr 100 ruppe pr hr  ,for the next 3 hr 50 rupee pr hr ,rest or remain hr 25 rupee pr 

no_of_hours = float(input("Hourse Spent :"))
bill = 0

if no_of_hours<=2:
    bill = no_of_hours*100
elif no_of_hours<=5:
    bill = 2* 100+(no_of_hours-2)*50
else:
    bill = 2*100 + 3*50 + (no_of_hours-5)*25
    
print("total bill : ",bill)

        