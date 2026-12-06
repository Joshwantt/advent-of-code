#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define LINE_SIZE 10

int getPasswordPartOne(FILE *fp, int dialMaximum, int dialMinimum, int dialStart) {

    typedef enum {
        TURN_LEFT  = -1,
        TURN_RIGHT =  1
    } TurnDirection;

    char line[LINE_SIZE] = {0};

    int dialPosition = dialStart;

    printf("The dial starts by pointing at %d:\n",dialPosition);

    int dialZeroCount = 0;

    while (fgets(line, sizeof(line), fp) != NULL) {
        TurnDirection direction = TURN_RIGHT;

        if (line[strlen(line)-1] != '\n') {
            return -1;
        }

        if (line[0] == 'L') {
            direction = TURN_LEFT;
        }

        char *integer = &line[1];

        int rawTurn = (int)strtol(integer,NULL,10);
        if (rawTurn == 0) {
            continue;
        }

        while (rawTurn > dialMaximum) {
            rawTurn -= dialMaximum-dialMinimum+1;
        }

        while (rawTurn < dialMinimum) {
            rawTurn += dialMaximum-dialMinimum+1;
        }

        int realTurn = rawTurn * direction;

        dialPosition += realTurn;

        if (dialPosition > dialMaximum) {
            dialPosition -= dialMaximum + 1;
        }
        else if (dialPosition < dialMinimum) 
        {
            dialPosition += dialMaximum + 1;
        }

        if (dialPosition == 0) {
            dialZeroCount += 1;
        }

        printf("The dial is rotated %d to point at %d \n",realTurn,dialPosition);
    }

    return dialZeroCount;
}

int getPasswordPartTwo(FILE *fp, int dialMaximum, int dialMinimum, int dialStart) {

    typedef enum {
        TURN_LEFT  = -1,
        TURN_RIGHT =  1
    } TurnDirection;

    char line[10] = {0};

    int dialPosition = dialStart;

    printf("The dial starts by pointing at %d:\n",dialPosition);

    int DialZeroCount = 0;

    while (fgets(line, sizeof(line), fp) != NULL) {
        TurnDirection direction = TURN_RIGHT;

        if (line[strlen(line)-1] != '\n') {
            return -1;
        }

        if (line[0] == 'L') {
            direction = TURN_LEFT;
        }

        char *integer = &line[1];

        int rawTurn = (int)strtol(integer,NULL,10);
        if (rawTurn == 0) {
            continue;
        }

        for (int i = 0; i != rawTurn; i++) 
        {
            dialPosition = dialPosition + (1*direction);

            if (dialPosition > dialMaximum) {
                dialPosition -= dialMaximum + 1;
            }
            else if (dialPosition < dialMinimum) 
            {
                dialPosition += dialMaximum + 1;
            } 
            if (dialPosition == 0) {
                DialZeroCount += 1;
            }
        }
        printf("The dial is rotated %d to point at %d \n",rawTurn*direction,dialPosition);
    }

    return DialZeroCount;
}


int main() {
    FILE *basicInput = fopen("input_basic", "r");

    int basicAnswer = getPasswordPartOne(basicInput, 99,0,50);

    fclose(basicInput);

    FILE *advancedInput = fopen("input_basic", "r");

    int advancedAnswer = getPasswordPartTwo(advancedInput, 99,0,50);

    fclose(advancedInput);

    printf("Basic Answer: %d\n",basicAnswer);
    printf("Advanced Answer: %d\n",advancedAnswer);
}
