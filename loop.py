import random
import time

while True:
    print("\n=== Python Loop Practice Menu ===")
    print("1. Print each character of 'PYTHON'")
    print("2. Count vowels in a string")
    print("3. Reverse a string")
    print("4. Print numbers 1 to 20")
    print("5. Print even numbers 2 to 50")
    print("6. Print numbers in reverse 10 to 1")
    print("7. Enter numbers until 0 (break)")
    print("8. Skip multiples of 5 (continue)")
    print("9. Use pass when number = 5")
    print("10. Loop with else block")
    print("11. Print characters of 'HELLO' with index")
    print("12. Print each word in sentence with position")
    print("13. Multiplication table 1 to 10 (nested loop)")
    print("14. Infinite loop printing 'Hello, World!'")
    print("15. Infinite loop stops after 5 seconds")
    print("16. Echo input until 'exit'")
    print("17. Print even numbers using while and continue")
    print("18. Ask until positive number entered")
    print("19. Print numbers except multiples of 3")
    print("20. Number guessing game (1–10)")
    print("21. Password check until correct")
    print("22. ATM PIN Verification (3 attempts)")
    print("0. Exit")
    
    choice = input("\nEnter your choice (0–22): ")

    if choice == "0":
        print("Exiting... Goodbye!")
        break

    elif choice == "1":
        for ch in "PYTHON":
            print(ch)

    elif choice == "2":
        text = input("Enter a string: ")
        vowels = "aeiouAEIOU"
        count = 0
        for ch in text:
            if ch in vowels:
                count += 1
        print("Number of vowels:", count)

    elif choice == "3":
        text = input("Enter a string: ")
        rev = ""
        for ch in text:
            rev = ch + rev
        print("Reversed string:", rev)

    elif choice == "4":
        for i in range(1, 21):
            print(i)

    elif choice == "5":
        for i in range(2, 51, 2):
            print(i)

    elif choice == "6":
        for i in range(10, 0, -1):
            print(i)

    elif choice == "7":
        while True:
            num = int(input("Enter a number (0 to stop): "))
            if num == 0:
                break

    elif choice == "8":
        for i in range(1, 51):
            if i % 5 == 0:
                continue
            print(i)

    elif choice == "9":
        for i in range(1, 11):
            if i == 5:
                pass
            print(i)

    elif choice == "10":
        for i in range(1, 11):
            print(i)
        else:
            print("Loop finished successfully")

    elif choice == "11":
        for index, ch in enumerate("HELLO"):
            print(f"Index {index}: {ch}")

    elif choice == "12":
        sentence = input("Enter a sentence: ")
        for index, word in enumerate(sentence.split(), start=1):
            print(f"Word {index}: {word}")

    elif choice == "13":
        for i in range(1, 11):
            for j in range(1, 11):
                print(f"{i} x {j} = {i*j}")
            print()

    elif choice == "14":
        while True:
            print("Hello, World!")

    elif choice == "15":
        # start = time.time()
        # while True:
        #     print("Hello, World!")
        #     if time.time() - start > 5:
        #         break
        while True:
            print("Hello, World!")
    stop = input("Type 'stop' to end: ")
    if stop.lower() == "stop":
        break


    elif choice == "16":
        while True:
            text = input("Enter something (type 'exit' to stop): ")
            if text.lower() == "exit":
                break
            print("You entered:", text)

    elif choice == "17":
        i = 0
        while i < 20:
            i += 1
            if i % 2 != 0:
                continue
            print(i)

    elif choice == "18":
        while True:
            num = int(input("Enter a positive number: "))
            if num > 0:
                print("Thank you!")
                break

    elif choice == "19":
        i = 1
        while i <= 30:
            if i % 3 != 0:
                print(i)
            i += 1

    elif choice == "20":
        secret = random.randint(1, 10)
        while True:
            guess = int(input("Guess a number between 1 and 10: "))
            if guess == secret:
                print("🎉 Correct! You guessed it!")
                break
            else:
                print("Try again!")

    elif choice == "21":
        correct_password = "admin123"
        while True:
            pwd = input("Enter password: ")
            if pwd == correct_password:
                print("Access granted!")
                break
            else:
                print("Wrong password, try again.")

    elif choice == "22":
        correct_pin = "1234"
        attempts = 3
        while attempts > 0:
            pin = input("Enter your 4-digit PIN: ")
            if pin == correct_pin:
                print("✅ Access Granted!")
                break
            else:
                attempts -= 1
                print(f"❌ Incorrect PIN. Attempts left: {attempts}")
        else:
            print("🚫 Account Locked.")

    else:
        print("Invalid choice! Please enter a number between 0–22.")
