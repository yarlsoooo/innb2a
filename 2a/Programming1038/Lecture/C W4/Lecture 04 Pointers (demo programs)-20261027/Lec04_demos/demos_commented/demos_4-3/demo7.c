/* demo7.c: walking an array of strings.
   Build and run: gcc -Wall demo7.c -o demo7 && ./demo7 */
#include <stdio.h>

int main(void)
{
    const char *suit[4] = {"Hearts", "Diamonds", "Clubs", "Spades"};

    for (int i = 0; i < 4; i++)
        printf("%s starts with %c\n", suit[i], *suit[i]);
    return 0;
}
