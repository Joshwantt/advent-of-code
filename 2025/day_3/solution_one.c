#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BANK_SIZE 1024

typedef struct {
    char *cells;
} Bank;

typedef struct {
    int value;
    size_t index;
} Value;

size_t getBankLen(Bank bank) {
    return strlen(bank.cells);
}

long getPackJoltage(FILE *fp) {

    char bankLine[BANK_SIZE] = {0};

    long result = 0;

    while (fgets(bankLine, sizeof(bankLine), fp) != NULL) {
        Bank bank;
        bank.cells = bankLine;

        size_t lenBank = getBankLen(bank);

        Value firstValue;
        firstValue.value = 0;
        firstValue.index = 0;

        Value secondValue;
        secondValue.value = 0;
        secondValue.index = 1;

        for (int i = 0; i < lenBank-2; i++) {
            int value = bank.cells[i] - '0';
            if (value > firstValue.value) {
                firstValue.value = value;
                firstValue.index = i;
                secondValue.index = i+1;
            }

            if (value == 9) {
                break;
            }
        }

        for (int i = lenBank-1; i > firstValue.index; i--){
            int value = bank.cells[i] - '0';

            if (value > secondValue.value) {
                secondValue.value = value;
                secondValue.index = i;
            }

            if (value == 9) {
                break;
            }
        }
        
        result += (firstValue.value*10)+secondValue.value;
        printf("value %d%d from index %ld and %ld\n",firstValue.value,secondValue.value,firstValue.index,secondValue.index);
    }

    return result;
}

int main() {
    FILE *basicInput = fopen("input", "r");

    long answer = getPackJoltage(basicInput);

    fclose(basicInput);

    printf("Basic Answer: %ld\n",answer);
}
