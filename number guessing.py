import random
number=random.randint(1,100)

print("welcome to number guessing game ")
print("pls guess a number between 1 and 100")

guess=int(input("enter a number/guess"))
if guess > number:
    print("number too high")
    if guess == number:
        print("conguraion you win")
        if guess < number:
            print("number too low")

print("the number was",number)