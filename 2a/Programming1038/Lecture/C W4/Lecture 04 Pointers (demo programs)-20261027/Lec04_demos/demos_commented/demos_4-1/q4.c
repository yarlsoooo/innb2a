/* q4.c: practice question 4 (Lecture 4-1).
   Build and run: gcc -Wall q4.c -o q4 && ./q4
   Expected: "Address of c" and "Address in pc" are the same; the values are 22, 22, 11,
   and finally c is 2.
   Predict the output on paper before you run it. */
#include <stdio.h>

int main(void)
{
    int *pc, c;
    c = 22;
    printf("Address of c: %p\n", (void *)&c);
    printf("Value of c: %d\n\n", c);

    pc = &c;
    printf("Address in pc: %p\n", (void *)pc);
    printf("Value at *pc: %d\n\n", *pc);

    c = 11;
    printf("Value at *pc: %d\n\n", *pc);

    *pc = 2;
    printf("Value of c: %d\n", c);
    return 0;
}
