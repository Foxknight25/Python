import random
money=500
ace=11
cards=[2,3,4,5,6,7,8,9,10,10,10,10,ace]
def hand_total(hand):
    total=sum(hand)
    aces=hand.count(11)
    while total>21 and aces>0:
        total=total-10
        aces=aces-1
    return total
print("Hello, welcome to blackjack, you have" ,money, "bucks")
playing="y"
while money>0 and playing=="y":
    player_hand=[]
    dealer_hand=[]
    bet=int(input("Place your bet: "))
    while 0>=bet or bet>money :
        print("Invalid input")
        bet=int(input("Place your bet: "))
    for _ in range(2):
        player_hand.append(random.choice(cards))
        dealer_hand.append(random.choice(cards))
    print(player_hand)
    print("Your hand is worth",hand_total(player_hand))
    hit=str(input("Wanna hit? y/n "))
    while hit=="y":
        player_hand.append(random.choice(cards))
        if 22>hand_total(player_hand):
            print(player_hand)
            print("Your hand is worth",hand_total(player_hand))
            hit=str(input("Wanna hit? y/n "))
        else:
            hit="n"
            print("Bust, you lose!")
            money=money-bet
            print(player_hand)
            print("Your hand is worth",hand_total(player_hand))
    if hand_total(player_hand)<=21:
        while hand_total(dealer_hand)<17:
            dealer_hand.append(random.choice(cards))
        if hand_total(dealer_hand)>21:
            print("You win, the dealer busted!")
            money=money+bet
        elif hand_total(dealer_hand)>hand_total(player_hand):
            print("You lose!")
            money=money-bet
            print("dealer:", hand_total(dealer_hand), "you:", hand_total(player_hand))
        elif hand_total(dealer_hand)<hand_total(player_hand):
            print("You win!")
            money=money+bet
            print("dealer:", hand_total(dealer_hand), "you:", hand_total(player_hand))
        else:
            print("It's a tie!")
            print("dealer:", hand_total(dealer_hand), "you:", hand_total(player_hand))
    print("You now have" ,money, "bucks")
    if money>0:
        playing=str(input("Play again? y/n "))
print("Thanks for playing, you finished with", money, "bucks.")

