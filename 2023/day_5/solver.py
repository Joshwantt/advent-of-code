import re

class Converter:
    def __init__(self, SourceStart, DestinationStart, Range):
        self.seedMap = {seed: seed - SourceStart + DestinationStart for seed in range(SourceStart, SourceStart + Range)}

    def convertSeed(self, seed):
        return self.seedMap.get(seed.number, seed.number)

class Seed:
    def __init__(self, Number):
        self.number = Number
        self.mapHistory = {'seed': Number}

    def addHistory(self, destination, number):
        self.mapHistory[destination] = number
        return self.mapHistory

    def updateNumber(self, number):
        self.number = number
        return self.number

class Map:
    def __init__(self, destCat, sourceCat, ConvList):
        self.DestinationCat = destCat
        self.SourceCat = sourceCat
        self.Converters = ConvList

class Almanac:
    def __init__(self, Seeds, Maps):
        self.seeds = Seeds
        self.maps = Maps
    
    def processAlmanac(self):
        for seed in self.seeds:
            for map in self.maps:
                for converter in map.Converters:
                    newSeed = converter.convertSeed(seed)
                    seed.addHistory(map.DestinationCat, newSeed)
                    if newSeed != seed.number:
                        seed.updateNumber(newSeed)
                        break  # Exit the loop once the conversion is successful

            print(seed.mapHistory)

    def lowestSeed(self):
        min_seed = None
        min_value = float('inf')

        for seed in self.seeds:
            last_destination_value = seed.mapHistory.get(list(seed.mapHistory.keys())[-1], seed.number)
            if last_destination_value < min_value:
                min_value = last_destination_value
                min_seed = seed.number

        return min_seed
    

# Read input from file
with open("input.txt", 'r') as file:
    file_content = file.read()

# Split the content into sections based on blank lines
mapsInput = [map.strip() for map in file_content.split('\n\n')]
seedsInput = mapsInput[0].replace('seeds: ', '').split(" ")

seeds = [Seed(int(seed)) for seed in seedsInput]  # Create Seed instances with int values
maps = []

for map_str in mapsInput[1:]:
    mapLines = map_str.split("\n")
    sourceCat = ""
    destCat = ""
    converters = []
    for line in mapLines:
        if '-to-' in line:
            catLine = line.split('-to-')
            sourceCat = catLine[0]
            destCat = catLine[1].replace(" map:", "")
        else:
            conLine = line.split(" ")
            converters.append(Converter(int(conLine[1]), int(conLine[0]), int(conLine[2])))

    maps.append(Map(destCat, sourceCat, converters))

almanac = Almanac(seeds, maps)
almanac.processAlmanac()

print(almanac.lowestSeed())