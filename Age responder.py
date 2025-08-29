while True:
    age = float(input("Enter your age: "))
    if age <= 0:
        print("Invalid age!")
    elif 0 < age <= 12:
        print("You are kid.")
    elif 13 <= age <= 19:
        print("You are a Teenager.")
    elif 20 <= age <= 59:
        print("You are an adult.")
    elif 60 <= age <= 122:
        print("You are an elder.")
    else:
        print("Invalid age!")