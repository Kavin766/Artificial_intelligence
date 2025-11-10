import random
import datetime
import sys

def greet(bot_name, birth_year):
    print(f"Hello! My name is {bot_name}.")
    print("I can help with weather updates, latest news, calculations, and more!")
    print("How can I assist you today?")

def remind_name():
    try:
        name = input("Please, remind me of your name: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nNo input. Exiting.")
        sys.exit(0)
    print(f"What a great name you have, {name}!")
    return name

def guess_age():
    print("Let me guess your age.\nEnter remainders of dividing your age by 3, 5, and 7.")
    try:
        r3 = int(input("Remainder when divided by 3: "))
        r5 = int(input("Remainder when divided by 5: "))
        r7 = int(input("Remainder when divided by 7: "))
    except ValueError:
        print("Please enter integer remainders. Try again.")
        return guess_age()
    except (EOFError, KeyboardInterrupt):
        print("\nInput closed. Returning to menu.")
        return None

    age = (r3 * 70 + r5 * 21 + r7 * 15) % 105
    print(f"Your age is {age}; that's a great age to start programming!")
    if age < 18:
        print("You're quite young! How about learning Python? It's great for beginners!")
    elif 18 <= age <= 30:
        print("A perfect age to get into serious coding! Maybe try learning some web development frameworks.")
    else:
        print("It's never too late to start coding! Consider exploring data science or machine learning.")
    return age

def weather_simulation():
    conditions = ["sunny", "rainy", "cloudy", "stormy", "snowy"]
    cond = random.choice(conditions)
    temp = random.randint(-10, 35)
    print("Today's weather:")
    print(f"The weather is {cond} with a temperature of {temp}°C.")

def latest_news():
    news = [
        "AI is transforming industries with unprecedented speed.",
        "NASA successfully lands rover on Mars, beginning new exploration mission.",
        "Python becomes the most popular programming language worldwide.",
        "Stock markets are experiencing fluctuations due to global economic concerns.",
        "Scientists discover new ways to tackle climate change."
    ]
    print("Here's the latest news headline for you:")
    print(random.choice(news))

def calculator():
    print("Welcome to the calculator! Options: +, -, *, /")
    try:
        a = float(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /): ").strip()
        b = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numbers. Returning to menu.")
        return
    except (EOFError, KeyboardInterrupt):
        print("\nInput closed. Returning to menu.")
        return

    if op == "+":
        print(f"The result is: {a + b}")
    elif op == "-":
        print(f"The result is: {a - b}")
    elif op == "*":
        print(f"The result is: {a * b}")
    elif op == "/":
        if b == 0:
            print("Error! Division by zero.")
        else:
            print(f"The result is: {a / b}")
    else:
        print("Invalid operator. Use +, -, *, or /.")

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because the light attracts bugs!",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
        "Why do Java developers wear glasses? Because they don’t C#.",
        "What’s a programmer’s favorite hangout place? Foo Bar!"
    ]
    print("Here's a joke for you:")
    print(random.choice(jokes))

def fun_fact():
    facts = [
        "Did you know? The first computer virus was created in 1983!",
        "Python is named after the comedy series 'Monty Python's Flying Circus'.",
        "The first high-level programming language was FORTRAN, created in 1957.",
        "The first 1 GB hard drive was released in 1980 and weighed over 500 pounds!"
    ]
    print("Here's a fun fact:")
    print(random.choice(facts))

def trivia_game():
    trivia = {
        "Who developed Python?": "Guido van Rossum",
        "What does 'HTML' stand for?": "HyperText Markup Language",
        "In what year was JavaScript created?": "1995",
        "What is the main use of CSS?": "Styling web pages"
    }
    q = random.choice(list(trivia.keys()))
    ans = input(f"Trivia Question: {q}\nYour answer: ")
    print("Correct!" if ans.strip().lower() == trivia[q].lower() else f"Wrong! The correct answer is: {trivia[q]}")

def motivational_message(name, age):
    if age is None:
        return
    if age < 25:
        print(f"You're still young, {name}. The world is full of opportunities! Keep learning and stay curious.")
    else:
        print(f"Remember, {name}, it's never too late to start something new. Success is a journey, not a race.")

def chatbot_options():
    print("\nI can do the following things:")
    print("1. Weather update\n2. Latest news\n3. Calculator\n4. Tell a joke\n5. Share a fun fact\n6. Play trivia\n7. Guess your age\n8. Exit")

def end(name):
    current_time = datetime.datetime.now().strftime("%H:%M")
    print(f"Thank you for chatting with me, {name}. It's {current_time} now. Have a great day!")
    print("Goodbye! See you next time.")

def main():
    greet("Sbot", "2021")
    name = remind_name()
    while True:
        chatbot_options()
        try:
            choice = input("Your choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nInput closed. Exiting.")
            break

        if choice == "1":
            weather_simulation()
        elif choice == "2":
            latest_news()
        elif choice == "3":
            calculator()
        elif choice == "4":
            tell_joke()
        elif choice == "5":
            fun_fact()
        elif choice == "6":
            trivia_game()
        elif choice == "7":
            age = guess_age()
            motivational_message(name, age)
        elif choice == "8":
            end(name)
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()