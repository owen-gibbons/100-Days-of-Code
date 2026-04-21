import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
size = nr_letters + nr_symbols + nr_numbers
nr_list = ["letters", "symbols", "numbers"]
password = ""
for num in range(size):
    choice = random.choice(nr_list)
    if choice == "letters":
        password += random.choice(letters)
        nr_letters -= 1
        if nr_letters == 0:
            nr_list.remove("letters")
    elif choice == "symbols":
        password += random.choice(symbols)
        nr_symbols -= 1
        if nr_symbols == 0:
            nr_list.remove("symbols")
    else:
        password += random.choice(numbers)
        nr_numbers -= 1
        if nr_numbers == 0:
            nr_list.remove("numbers")
print(password)