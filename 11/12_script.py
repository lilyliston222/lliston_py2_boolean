# Boolean decision tree for eating out

# Initial question
print("Should I eat out?")
print()

# Ask if they have money
has_money = input("Do you have money? (yes/no): ").lower() == "yes"

if not has_money:
    print("Do not eat out")
else:
    # Ask if they are hungry
    is_hungry = input("Are you hungry? (yes/no): ").lower() == "yes"
    
    if not is_hungry:
        print("Do not eat out")
    else:
        # Ask if they have food at home
        has_food_at_home = input("Do you have food at home? (yes/no): ").lower() == "yes"
        
        if not has_food_at_home:
            print("Yes, you can eat out")
        else:
            print("Do not eat out")
