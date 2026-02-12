import random   # importing module

# Generate a random integer between 10 and 20
number = random.randint(10, 20)

# Take input from user
guess = int(input("Enter a number between 10 and 20: "))

# Compare the random number with user input
if guess == number:
    print("🎉 Congratulations! You guessed correctly.")
else:
    print("❌ Sorry! Your guess is incorrect.")
    print("The correct number was:", number)
