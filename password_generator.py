import string
import random
import sys


def main():
    while True:
        ask = input("Do you want to generate password (y/n): ")
        if ask in 'y':
            get_preferences()
        elif ask in 'n':
            print("Exiting program securely!!")
            break
        else:
            print("enter valid choice")


def get_preferences():
    length1 = int(input("Enter length of password: "))
    lowercase1 = int(input("Enter how many lowercase u want: "))
    uppercase1 = int(input("Enter how many uppercase you want: "))
    digit1 = int(input("Enter how many digits you want: "))
    symbols1 = int(input("Enter how many symbols you want: "))
    if length1 != lowercase1+uppercase1+digit1+symbols1:
        print("the no of character set u want should be equal to the length of character")
        main()
    password(lowercase1, uppercase1, digit1, symbols1)


def password(lowercase1, uppercase1, digit1, symbols1):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digit = string.digits
    symbols = string.punctuation
    password = ''
    for i in range(lowercase1):
        password += random.choice(lowercase)
    for i in range(uppercase1):
        password += random.choice(uppercase)
    for i in range(digit1):
        password += random.choice(digit)
    for i in range(symbols1):
        password += random.choice(symbols)
    passlist = list(password)
    random.shuffle(passlist)
    shuffeled_string = ''.join(passlist)
    print(f"your password is {shuffeled_string}")


main()
