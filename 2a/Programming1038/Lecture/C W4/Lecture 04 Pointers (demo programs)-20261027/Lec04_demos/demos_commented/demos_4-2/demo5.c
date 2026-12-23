/* demo5.c: walking an array with ptr++.
   Build and run: gcc -Wall demo5.c -o demo5 && ./demo5
   The last hex digit of the addresses steps by 4 each line. */
#include <stdio.h>

int main(void)
{
    int arr[5] = {10, 20, 30, 40, 50};
    int *ptr = arr;

    for (int i = 0; i < 5; i++) {
        printf("Addr = %p  Val = %d\n", (void *)ptr, *ptr);
        ptr++;
    }
    return 0;
}
