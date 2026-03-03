print("Welcome to the tip calculator ")
total_bill = float(input("What was the total bill? $"))
tip_to_give = int(input("How much tip would you like to give 10, 12, 0r 15? "))
Num_of_people = int(input("How many people to split the bill"))
tip_in_percent = tip_to_give / 100
total_tip =  total_bill * tip_in_percent
bill = total_tip + total_bill
bill_for_each_person = bill / Num_of_people
final_bill = round(bill_for_each_person, 2)
final_bill =  "{:.2f}".format(bill_for_each_person)
"""To make it be in a decimal of 2 where the round function has been bypassed, use "{:.2f}".format"""
print(f"Each person should pay {final_bill}")