/* demo8.c: swap pointers, not strings.
   Build and run: gcc -Wall demo8.c -o demo8 && ./demo8
   Expected: Diamonds Hearts */
#include <stdio.h>

int main(void)
{
    const char *s[2] = {"Hearts", "Diamonds"};

    const char *tmp = s[0];
    s[0] = s[1];
    s[1] = tmp;

    printf("%s %s\n", s[0], s[1]);
    return 0;
}
