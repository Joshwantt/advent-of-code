import csv
import re

def flatten(array):
    flatList = []
    for obj in array:
        flatList += obj
    return flatList

bagLimits = {
    'red': 12,
    'green': 13,
    'blue': 14
}

class CubeBag:
    def __init__(self, red, green, blue):
        self.red = red
        self.green = green
        self.blue = blue
    
    def toString(self):
        return "red: "+str(self.red) + " / green: "+str(self.green)+" / blue: " +str(self.blue)

    def updateMaximum(self, color, num_cubes):
        # Update the cube count for the specified color
        current_count = getattr(self, color)
        setattr(self, color, max(current_count, num_cubes))

    def is_game_possible(self):
        for color in ['red', 'green', 'blue']:
            if getattr(self, color) > bagLimits[color]:
                return False            
        return True
    
    def setPower(self):
        return self.red*self.green*self.blue

possibleGames = 0
maximumPower = 0

with open('input.txt', newline='') as file:
    input_data = file.readlines()

for row in input_data:
    match = re.match(r'Game (\d+): (.+)', row.strip())
    if match:
        gameNumber = match.group(1)
        gameString = match.group(2).split(";")
        bag = CubeBag(red=0,green=0,blue=0)

        for round in gameString:
            cleanRound = round.strip()
            for ball in cleanRound.split(","):
                print(ball.strip())
                for color in ['red', 'green', 'blue']:
                    if color in ball:
                        # Extract the number of cubes for the current color
                        num_cubes = int(re.search(r'\d+', ball.strip()).group(0))
                        bag.updateMaximum(color,num_cubes)

            
        if bag.is_game_possible():
            possibleGames += int(gameNumber)

        maximumPower += bag.setPower()


print("Sum of IDs of possible games:", possibleGames)
print("Max power:", maximumPower)