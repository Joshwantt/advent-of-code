class Schematic:
    def __init__(self, matrix):
        self.matrix = matrix

    def getSchematic(self):
        return self.matrix

    def getHeight(self):
        return len(self.matrix)-1

    def isGear(self,x,y):
        return self.getValue(x,y) == '*'

    def getWidth(self):
        return len(self.matrix[0])-3
        
    def getValue(self,x,y):
        return self.matrix[y][x]
        
    def isValidPosition(self,x,y):
        
        if x < 0 or x > self.getWidth():
            return False
        if y < 0 or y > self.getHeight():
            return False
        
        return True
    
    def getNonNumericSymbols(self):
        non_numeric_symbols = set()
        for row in self.matrix:
            for symbol in row:
                if not symbol.isdigit() and symbol != '.' and symbol != '\r' and symbol != '\n':
                    non_numeric_symbols.add(symbol)
        return list(non_numeric_symbols)
    
    def hasAdjacentSymbol(self,x,y):

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

        for dx, dy in directions:
            targetX = x+dx
            targerY = y+dy
            if self.isValidPosition(targetX,targerY):
                adjacentChar = self.getValue(targetX,targerY)
                for symbol in self.getNonNumericSymbols():
                    if adjacentChar == symbol:
                        return True
        
        return False
    
    def getAdjacentNumbers(self,x,y):

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

        numbers = []

        for dx, dy in directions:
            targetX = x+dx
            targerY = y+dy
            if self.isValidPosition(targetX,targerY):
                adjacentChar = self.getValue(targetX,targerY)
                if adjacentChar.isdigit():
                    posPart = self.concatConsecutiveNumbersPos(targetX,targerY)
                    negPart = self.concatConsecutiveNumbersNeg(targetX,targerY)
                    if negPart+posPart not in numbers:
                        numbers.append(negPart+posPart)


        if len(numbers) == 2:
            return int(numbers[0])*int(numbers[1])
        else:
            return 0
        

    def isNumber(self,x,y):
        return self.matrix[y][x].isdigit()
    
    def concatConsecutiveNumbersPos(self,x,y):
        values = []
        offset = 0
        scanning = True
        while scanning:
            targetX=x+offset
            if self.isNumber(targetX,y) and self.isValidPosition(targetX,y):
                values += self.getValue(targetX,y)
                offset += 1
            else:
                scanning = False
        return "".join(values)
    
    def concatConsecutiveNumbersNeg(self,x,y):
        values = []
        offset = -1
        scanning = True
        while scanning:
            targetX=x+offset
            if self.isNumber(targetX,y) and self.isValidPosition(targetX,y):
                values += self.getValue(targetX,y)
                offset += -1
            else:
                scanning = False
        values.reverse()
        return "".join(values)
    
    def sumPartNumbers(self):
        partNumbers = 0
        for y in range(0,self.getHeight()+1):
            xoffset = 0
            for x in range(0,self.getWidth()+1):
                if self.isValidPosition(x+xoffset,y):
                    if self.isNumber(x+xoffset,y) and self.hasAdjacentSymbol(x+xoffset,y):
                        posPart = self.concatConsecutiveNumbersPos(x+xoffset,y)
                        negPart = self.concatConsecutiveNumbersNeg(x+xoffset,y)
                        xoffset += len(posPart)
                        partNumbers += int(negPart+posPart)

        return partNumbers
    
    def sumTwoValidGears(self):
        gearPairs = 0
        for y in range(0,self.getHeight()+1):
            for x in range(0,self.getWidth()+1):
                if self.isGear(x,y):
                    gearPairs += self.getAdjacentNumbers(x,y)

        return gearPairs

with open('input.txt', newline='') as file:
    input_data = file.readlines()



engine = Schematic(input_data)


PartA = engine.sumPartNumbers()
print(PartA)

PartB = engine.sumTwoValidGears()
print(PartB)




