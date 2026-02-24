import random

target=21
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
user_total=0

choice = input("Press 'Y' or 'N' :").lower()
if choice == 'y':
    user = random.choices(cards, k=2)
    c1 = random.choices(cards)
    c2 = random.choices(cards)

    print(f"Your card :{user}")
    print("Computer card-1 :",c1)

    print("\n")

    user_total = sum(user)

    if 11 in user and user_total >21 :
        replace=user.index(11)
        user[replace]=1
    user_total = sum(user)

    print("Your Total is :", user_total)
    user_choice_2 = input("Press 'Y' to other card 'N' for no card :").lower()
    if user_choice_2 == 'y':
        new_card = random.randint(1,11)
        print("New card :",new_card)
        user_total += new_card
        print("Your new Total is :",user_total)

    print("Computer card-2 :",c2)
    computer_total =sum(c1+c2)
    print("Computer Total :",computer_total)

    if user_total>21:
        print("Out of range computer wins !")
    if user_total<computer_total<=21:
        print("You Lost !")
    elif computer_total<user_total<=21:
        print("You won !")
    elif user_total==computer_total :
        print("Match Draws...")
    else :
        print("User Win's")
    
elif choice == 'n':
    print("Thank you !")

else:
    print("Not VALID Comment")