/* demo1.c: an address and a pointer.
   Build and run: gcc -Wall demo1.c -o demo1 && ./demo1
   Expected: &a and aPtr print the same address; a and *aPtr both print 7.
   The address changes from run to run, and that is normal.
   Try: print &aPtr as well. Is it the same address as &a? */
#include <stdio.h>

int main(void)
{
    int a = 7;
    int *aPtr = &a;

    printf("&a    = %p\n", (void *)&a);
    printf("aPtr  = %p\n", (void *)aPtr);
    printf("a     = %d\n", a);
    printf("*aPtr = %d\n", *aPtr);
    return 0;
}
