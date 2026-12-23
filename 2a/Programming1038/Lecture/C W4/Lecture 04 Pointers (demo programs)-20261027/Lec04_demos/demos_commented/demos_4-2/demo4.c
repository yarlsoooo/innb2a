/* demo4.c: pointer to const.
   Compile as is: gcc -Wall demo4.c -o demo4   -> error on the marked line.
   Then delete that line and compile again: it builds cleanly. */
int main(void)
{
    int i = 10, j = 20;
    const int *ptr = &i;
    ptr = &j;        /* fine: ptr may move */
    *ptr = 30;       /* ERROR: read-only through ptr */
    return 0;
}
