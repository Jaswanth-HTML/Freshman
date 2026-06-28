import sys

def a_and_b(a, b):
    if a == 1:
        prob_student = 0.3
        if b == 1:
            prob_dinning = 0.75
        else:
            prob_dinning = 0.25
        print(f"\nProbability of given B is :- {prob_dinning}")

    elif a == 2:
        prob_student = 0.7
        if b == 1:
            prob_dinning = 0.6
        else:
            prob_dinning = 0.4
        print(f"\nProbability of given B is :- {prob_dinning}")

    prob_a_and_b = prob_student * prob_dinning
    return round(prob_a_and_b, 3)

try:
    print("\nCheck the Probability of any event occuring. First enter your choices.")

    print("\nIs the student a Freshman?\n1. Yes\n2. No")
    a = int(input("Enter choice (1/2):- "))
    
    if a not in [1, 2]:
        print("\ninvalid choice.")
        sys.exit()

    print("\nIs the student eating in the dinning hall\n1. Yes\n2. No")
    b = int(input("Enter choice (1/2):- "))

    if b not in [1, 2]:
        print("\ninvalid choice.")
        sys.exit()

    result = a_and_b(a, b)
    print(f"Here is the probability of both the events occuring:- {result}")
except ValueError:
    print("\ninvalid input.")
    sys.exit()