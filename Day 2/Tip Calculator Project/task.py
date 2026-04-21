print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

tipDec = float(tip/100) + 1
tipFinal = float((bill / people) * tipDec)
print("$" + str(round(tipFinal, 2)))

