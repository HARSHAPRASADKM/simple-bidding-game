from art import logo
print(logo)

def winner_calculate(bidding_record):
    highest_amount=0
    winner=""
    for bidder in bidding_record:
        bidding_amount = bidding_record[bidder]
        if bidding_amount > highest_amount:
            highest_amount=bidding_amount
            winner = bidder
    print(f"the winner of the auction is {winner} and has a bid of {highest_amount}")

bid={}
while_bidding = True
while while_bidding:
    name=input("enter your name: ")
    prize=int(input("enter the bid that you want to play :  $"))
    bid[name]=prize
    continue_bidding=input("if you want to continue bidding type : yes or no").lower()
    if continue_bidding == "no":
        while_bidding= False
        winner_calculate(bid)
    else :
        while_bidding= True



