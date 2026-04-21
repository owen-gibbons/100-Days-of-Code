# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
print("Hello")
print("\n" * 100)
more_people = "yes"
auction = {}
while more_people == "yes":
    name = input("What is your name? ")
    bid = input("What is your bid? ")
    auction[name] = int(bid)
    more_people = input("Are there any more bids? yes/no:\n").lower()
maxBid = 0
maxBidder = ""
for person in auction:
    if auction[person] > maxBid:
        maxBid = auction[person]
        maxBidder = person
print(f"The max bid is {maxBid} from {maxBidder}")


