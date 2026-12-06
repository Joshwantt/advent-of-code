import csv
import re
from word2number import w2n

def flatten(array):
    flatList = []
    for object in array:
        flatList += object
    return flatList

def extractNumbers(row):
    wordsReplace = [
        'one',
        'two',
        'three',
        'four',
        'five',
        'six',
        'seven',
        'eight',
        'nine',
        '1',
        '2',
        '3',
        '4',
        '5',
        '6',
        '7',
        '8',
        '9'
    ]

    output = {}

    for word in wordsReplace:
        index = -1
        while True:
            index = row.find(word, index + 1)
            if index == -1:
                break
            output[index] = w2n.word_to_num(word)

    return dict(sorted(output.items()))


with open('input.csv', newline='') as csvfile:
    input_data = flatten(list(csv.reader(csvfile)))

answer = 0

for row in input_data:
    parseWords = list(extractNumbers(row).items())
    low = str(parseWords[0][1])
    high = str(parseWords[-1][1])
    answer += int(low+high)
    print("input: "+ row + " / low: "+low+" / high: "+high)
    print(parseWords)

print(answer)