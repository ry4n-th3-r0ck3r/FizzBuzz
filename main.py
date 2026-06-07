while True:
    user_input = input("Enter a number or 's' to stop: ")

    if user_input.lower() == "s":
        print("Goodbye!")
        break

    try:

        n = int(user_input)

        if n % 5 == 0 and n % 3 == 0:
            print("FizzBuzz")
        elif n % 3 == 0:
            print("Fizz")
        elif n % 5 == 0:
            print("Buzz")
        else:
            print(n)

    except ValueError:
        print("Please enter an integer. Or s to quit.")