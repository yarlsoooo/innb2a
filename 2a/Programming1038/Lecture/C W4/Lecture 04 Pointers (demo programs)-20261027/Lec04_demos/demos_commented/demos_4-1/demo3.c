/* demo3.c: dereferencing NULL.
   Build and run: gcc -Wall demo3.c -o demo3 && ./demo3
   Expected: prints "about to write..." and then crashes with a segmentation fault.
   Try: declare an int variable and make p point at it instead of NULL. Does it still crash? */
#include <stdio.h>

int main(void)
{
    int *p = NULL;     // points at nothing
    printf("about to write...\n");
    fflush(stdout);
    *p = 5;            // crash
    printf("never reached\n");
    return 0;
}
