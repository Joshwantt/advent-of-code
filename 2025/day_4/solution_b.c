#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

#define BUFFER_SIZE 204800


char** readFile(char* file, size_t *rowsOut, size_t *colsOut) {
    FILE *input = fopen(file, "rb");

    if (!input) {
        return NULL;
    }

    char buffer[BUFFER_SIZE];
    size_t rows = 0;
    size_t cols = 0;

    while(fgets(buffer, sizeof(buffer), input)) {
        size_t len = strcspn(buffer, "\n");
        if (len > cols) {
            cols = len;
        }
        rows++;
    }

    if (rows == 0 || cols == 0) {
        return NULL;
        //something has gone wrong with my attempt to determine the input size
    }

    char **data = malloc(rows * sizeof(char *));
    for (size_t i = 0; i < rows; i++) {
        data[i] = malloc(cols + 1);
    } //attempt to create a **char with malloc

    rewind(input);

    for(size_t i = 0; i < rows; i++) {
        fgets(buffer,sizeof(buffer),input);
        buffer[strcspn(buffer, "\n")] = '\0'; //replace the index of newline with null terminator?

        strcpy(data[i], buffer); 
    }

    fclose(input);

    *rowsOut = rows;
    *colsOut = cols;

    return data;

}

bool checkPosition(char** data, size_t row, size_t col, char symbol) {
    return data[row][col] == symbol;
}

bool checkRoll(char** data, size_t maxRows, size_t maxCols, size_t row, size_t col) {
    int adjacentPapers = 0;
    char paperSymbol = '@';

    bool hasUp = row > 0;
    bool hasDown = row + 1 < maxRows;
    bool hasLeft = col > 0;
    bool hasRight = col + 1 < maxCols;

    // top row (row, col)
    if (hasUp && hasLeft) {
        if (checkPosition(data, row-1, col-1, paperSymbol)) adjacentPapers++;
    }
    if (hasUp) {
        if (checkPosition(data, row-1, col, paperSymbol)) adjacentPapers++;
    }
    if (hasUp && hasRight) {
        if (checkPosition(data, row-1, col+1, paperSymbol)) adjacentPapers++;
    }

    // middle row (row, col)
    if (hasLeft) {
        if (checkPosition(data, row, col-1, paperSymbol)) adjacentPapers++;
    }
    if (hasRight) {
        if (checkPosition(data, row, col+1, paperSymbol)) adjacentPapers++;
    }

    // bottom row (row, col)
    if (hasDown && hasLeft) {
        if (checkPosition(data, row+1, col-1, paperSymbol)) adjacentPapers++;
    }
    if (hasDown) {
        if (checkPosition(data, row+1, col, paperSymbol)) adjacentPapers++;
    }
    if (hasDown && hasRight) {
        if (checkPosition(data, row+1, col+1, paperSymbol)) adjacentPapers++;
    }

    bool isFree = adjacentPapers < 4;

    if(isFree) {
        printf("valid location found at row: %ld, col: %ld\n",row,col);
    }

    return isFree;   
}

int getValidRolls(char** data, size_t rows, size_t cols) {
    int result = 0;
    bool resultChanged = true;
    while (resultChanged) {
        int startResult = result;
        for(size_t row = 0; row < rows; row++){
            for(size_t col = 0; col < cols; col++) {

                if(data[row][col] == '.') {
                    continue;
                }

                if (data[row][col] == '@') {
                    if (checkRoll(data, rows, cols, row, col)) {
                        data[row][col] = '.';
                        result++;
                    }
                }
            }
        }
        resultChanged = (startResult != result);
    }
    return result;
}


int main() {

    size_t rows = 0;
    size_t cols = 0;

    char** basic = readFile("input",&rows,&cols);

    int result = getValidRolls(basic, rows, cols);

    printf("valid rolls: %d\n",result);

    free(basic);
}
