/* demo2.c: changing a variable through a pointer.
   Build and run: gcc -Wall demo2.c -o demo2 && ./demo2
   Expected: prints 9, although x was never assigned 9 directly.
   Try: print &x and p before the change. Why are they the same? */
#include <stdio.h>

int main(void)
{
    int x = 5;
    int *p = &x;
    *p = 9;
    printf("%d\n", x);   // prints 9
    return 0;
}
