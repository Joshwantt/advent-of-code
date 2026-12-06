import re

class Card:
    def __init__(self, winningNumbers, myNumbers, cardNumber):
        self.winningNumbers = winningNumbers
        self.myNumbers = myNumbers
        self.cardNumber = cardNumber
    
    def getWins(self):
        wins = 0
        for number in self.winningNumbers:
            if (number in self.myNumbers):
                wins += 1
        
        return int(wins)
    
    def toString(self):
        return "Card: "+self.cardNumber+": "+ " ".join(self.winningNumbers)+" | "+ " ".join(self.myNumbers)
    
    def getCardNum(self):
        return self.cardNumber

    def getScore(self):
        wins = 0
        for number in self.winningNumbers:
            if (number in self.myNumbers):
                wins +=1
        
        if wins < 2:
            return wins
        else:
            return 2**(wins-1)
        
class CardPile:
    def __init__(self, cards):
        self.cards = cards
    
    def addCard(self, card):
        self.cards.append(card)

    def getLength(self):
        return len(self.cards)
    
    def printPile(self):
        for card in self.cards:
            print(card.toString())

    def processCards(self):
        for card in self.cards:
            wins = card.getWins()
            if wins > 0:
                for i in range(0,wins):
                    if int(card.getCardNum())+i < self.getLength()-1:
                        self.addCard(self.cards[int(card.getCardNum())+i])


with open("input.txt", "r") as file:
    scratchCards = [line.strip() for line in file]

pileScore = 0
pile = []

for card in scratchCards:
    pattern = r"Card\s+(\d+): ([\d\s]+) \| ([\d\s]+)"
    
    match = re.match(pattern, card)
    
    if match:

        cardNumber = match.group(1)

        winningNumbers = match.group(2).split()
        myNumbers = match.group(3).split()

        round = Card(winningNumbers,myNumbers,cardNumber)
        pile.append(round)
        pileScore += round.getScore()

Cards = CardPile(pile)
print("processing cards be patient.")
Cards.processCards()
NumberCards = Cards.getLength()

print("total Score: "+ str(pileScore))
print("total length: "+ str(NumberCards))


