#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

#define BUFFER_SIZE 32


char* readFile(char* file) {
    FILE *input = fopen(file, "rb");

    if (!input) {
        return NULL;
    }

    if (fseek(input, 0, SEEK_END) == -1) {
        fclose(input);
        return NULL;
    }

    long sizelong = ftell(input);

    if (sizelong < 0) {
        fclose(input);
        return NULL;
    }

    size_t size = (size_t)sizelong;

    char *data = malloc(size+1);

    rewind(input);

    size_t read = fread(data, 1, size, input);

    data[read] = '\0';

    fclose(input);

    return data;
}

long getPairNumbers(char* lower, char* upper) {

    long intLower = strtol(lower,NULL,10);
    long intUpper = strtol(upper,NULL,10);
    long result = 0;
    
    for(long i = intLower; i <= intUpper; i++) {
            char buffer[BUFFER_SIZE] = {0};
            snprintf(buffer, sizeof(buffer),"%ld",i);

            if (strlen(buffer) % 2 != 0 || buffer[0] == '0') {
                continue;
            }

            size_t len = strlen(buffer)/2;
            char *secondHalf = &buffer[len];
            char firstHalf[BUFFER_SIZE];
            firstHalf[len] = '\0';

            memcpy(&firstHalf, &buffer,len);

            int intFirstHalf = strtol(firstHalf,NULL,10);
            int intSecondHalf = strtol(secondHalf,NULL,10);

            if (intFirstHalf == intSecondHalf) {
                printf("---%s---first half value: %s, second half: %s\n",buffer,firstHalf,secondHalf);
                result += i;
            }
    }
    return result;
}

long getPairNumbersAdv(char* lower, char* upper) {

    long intLower = strtol(lower,NULL,10);
    long intUpper = strtol(upper,NULL,10);
    long result = 0;
    
    for(long i = intLower; i <= intUpper; i++) {
            char buffer[BUFFER_SIZE] = {0};
            snprintf(buffer, sizeof(buffer),"%ld",i);

            if (strlen(buffer) == 0) {
                continue;
            }
            
            size_t len = strlen(buffer);
            for (int j = 1; j < len; j++) {
                if (len % j != 0) {
                    continue;
                }

                char pattern[BUFFER_SIZE] = {0};
                
                memcpy(pattern, buffer,j);
                pattern[j] = '\0';
                size_t patternLength = strlen(pattern);

                bool idInvalid = true;

                for (size_t pos = 0; pos < len; pos += patternLength) {
                    if (memcmp(pattern, &buffer[pos], patternLength) != 0) {
                        idInvalid = false;
                        break;
                    }
                }
                if (idInvalid) {
                    result += i;
                    break;
                }
            }
    }
    return result;
}

long getBasicAnswer(char* input) {
    long nextCommaPosition = 0;
    long prevCommaPosition = 0;
    long DashPosition = 0;
    long result = 0;

    for(long i = 0; i <= strlen(input); i++) {
        if (input[i] == '-') {
            DashPosition = i;
        } else if (input[i] == ',' || input[i] == '\0') {
            nextCommaPosition = i;
            size_t lowerLength = DashPosition-prevCommaPosition;
            size_t upperLength = nextCommaPosition-DashPosition;

            char lowerValue[BUFFER_SIZE] = {0};
            char upperValue[BUFFER_SIZE] = {0};

            memcpy(&lowerValue, &input[prevCommaPosition], lowerLength);
            memcpy(&upperValue, &input[DashPosition+1], upperLength);

            lowerValue[lowerLength] = '\0';
            upperValue[upperLength] = '\0';

            printf("lower value: %s, upper value: %s\n",lowerValue,upperValue);
            prevCommaPosition = nextCommaPosition+1;
            nextCommaPosition = i;
            DashPosition = i;

            result += getPairNumbers(lowerValue,upperValue);
        }
    }
    return result;
}

long getAdvancedAnswer(char* input) {
    long nextCommaPosition = 0;
    long prevCommaPosition = 0;
    long DashPosition = 0;
    long result = 0;

    for(long i = 0; i <= strlen(input); i++) {
        if (input[i] == '-') {
            DashPosition = i;
        } else if (input[i] == ',' || input[i] == '\0') {
            nextCommaPosition = i;
            size_t lowerLength = DashPosition-prevCommaPosition;
            size_t upperLength = nextCommaPosition-DashPosition;

            char lowerValue[BUFFER_SIZE];
            char upperValue[BUFFER_SIZE];

            memcpy(&lowerValue, &input[prevCommaPosition], lowerLength);
            memcpy(&upperValue, &input[DashPosition+1], upperLength);

            lowerValue[lowerLength] = '\0';
            upperValue[upperLength] = '\0';

            printf("lower value: %s, upper value: %s\n",lowerValue,upperValue);
            prevCommaPosition = nextCommaPosition+1;
            nextCommaPosition = i;
            DashPosition = i;

            result += getPairNumbersAdv(lowerValue,upperValue);
        }
    }
    return result;
}

int main() {

    char* basic = readFile("input");

    long answer = getBasicAnswer(basic);
    printf("Basic Answer: %ld\n",answer);

    long advAndser = getAdvancedAnswer(basic);
    printf("Advanced Answer: %ld\n",advAndser);

    free(basic);
}
