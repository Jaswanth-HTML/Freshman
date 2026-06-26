def a_and_b(a, b):
    
    if a == 1:
        prob_student = 0.3
        if b == 1:
            prob_dinning = 0.75
        else:
            prob_dinning = 0.25
        print(f"\nProbability of given B is :- {prob_dinning}")

    if a == 2:
        prob_student = 0.7
        if b == 1:
            prob_dinning = 0.6
        else:
            prob_dinning = 0.4
        print(f"\nProbability of given B is :- {prob_dinning}")

    prob_a_and_b = prob_student * prob_dinning
    print(round(prob_a_and_b, 3))

    try:
        print("\nCheck the Probability of any event occuring. First enter your choices.")

        print("\nIs the student a Freshman?\n1. Yes\n2. No")
        a = int(input("Enter choice (1/2):- "))

        print("\nIs the student eating in the dinning hall\n1. Yes\n2. No")
        b = int(input("Enter choice (1/2):- "))

        if a != 1 and a != 2:
            if b != 1 and b != 2:
                print("invalid.")

        print(f"Here is the probability of both the events occuring:- {a_and_b(a, b)}")
    except ValueError:
        print("invalid input please enter numbers 1 or 2.")