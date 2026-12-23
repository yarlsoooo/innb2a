/* demo6.c: string literal versus char array.
   Build and run in a terminal: gcc -Wall demo6.c -o demo6 && ./demo6
   Expected: prints Jello, then a segmentation fault. */
#include <stdio.h>

int main(void)
{
    char *p = "hello";     /* points at a read-only literal */
    char a[] = "hello";    /* your own modifiable copy */

    a[0] = 'J';
    printf("%s\n", a);     /* Jello */
    fflush(stdout);        /* make sure it prints before the crash */

    p[0] = 'J';            /* crash: writing to a literal */
    printf("%s\n", p);
    return 0;
}
