/* demo9.c: the step size depends on the pointer type.
   Build and run: gcc -Wall demo9.c -o demo9 && ./demo9
   Expected: 1 4 8 on a typical 64-bit system. */
#include <stdio.h>

int main(void)
{
    char c[2];
    int n[2];
    double d[2];
    char *pc = c;
    int *pn = n;
    double *pd = d;

    printf("%td %td %td\n",
           (char *)(pc + 1) - (char *)pc,
           (char *)(pn + 1) - (char *)pn,
           (char *)(pd + 1) - (char *)pd);
    return 0;
}
