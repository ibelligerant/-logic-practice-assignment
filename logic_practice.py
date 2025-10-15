# Joshua Thompson
# October 14, 2025
# IT 15000 - Module 8: Hands-On Python Logic Practice
# Task 1: Basic Selection Structure

temperature = float(input("Enter the temperature in Fahrenheit: "))

if temperature >= 70:
    print("It's warm enough for a walk outside.")
else:
   print("It's a bit chilly - you might need a jacket!")

   # Task 2: Relational Comparison Operators

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"{num1} == {num2}: {num1 == num2}")
print(f"{num1} != {num2}: {num1 != num2}")
print(f"{num1} < {num2}: {num1 < num2}")
print(f"{num1} > {num2}: {num1 > num2}")
print(f"{num1} <= {num2}: {num1 <= num2}")
print(f"{num1} >= {num2}: {num1 >= num2}")

# Task 3: AND Logic

score = int(input("Enter your test score: "))
attendance = int(input("Enter your attendance percentage: "))

if score >= 70 and attendance >= 80:
    print("You passed the course!")
else:
    print("You did not pass improve your score or attendance.")

    # Task 4: OR Logic

has_ticket = input("Do you have a concert ticket? (yes/no): ").lower()
on_guest_list = input("Are you on the guest list? (yes/no): ").lower()

if has_ticket == "yes" or on_guest_list == "yes":
    print("You may enter the concert.")
else:
    print("Access denied: ticket or guest list required.")

    # Task 5: NOT Logic

is_banned = input("Are you banned from the server? (yes/no): ").lower()

if not is_banned == "yes":
    print("Welcome back to the server!")
else:
    print("Access denied due to ban.")

   # Task 6: Combining AND/OR with Precedence (New Scenario)

purchase_total = float(input("Enter your total purchase amount: $"))
loyalty_member = input("Are you a loyalty program member? (yes/no): ").lower()
referral = input("Did you refer a friend this month? (yes/no): ").lower()

# Customer qualifies if:
#   - they spent at least $100
#   AND
#   - they are either a loyalty member OR referred a friend
if purchase_total >= 100 and (loyalty_member == "yes" or referral == "yes"):
    print("Congratulations! You qualify for the VIP discount.")
else:
    print("Sorry, you do not qualify for the VIP discount.")

