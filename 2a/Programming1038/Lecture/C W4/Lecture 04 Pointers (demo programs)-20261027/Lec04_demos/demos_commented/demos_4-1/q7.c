/* q7.c: practice questions 6 and 7 (Lecture 4-1).
   Build and run: gcc -Wall q7.c -o q7 && ./q7
   Expected: 60 (read *ptr1 = *ptr2 = *ptr3 as i = j = k).
   Try: change the assignments, predict the output first, then run it. */
#include <stdio.h>

int main(void)
{
    int *ptr1, *ptr2, *ptr3;
    int i = 10, j = 20, k = 30;
    ptr1 = &i;
    ptr2 = &j;
    ptr3 = &k;
    *ptr1 = *ptr2 = *ptr3;
    k = i + j;
    printf("%d\n", *ptr3);
    return 0;
}
