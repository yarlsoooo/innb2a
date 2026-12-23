/*
 * lab006.c -- search for a target integer in an array.
 *
 * Two implementations are provided:
 *   - search_iterative: scans the whole array with a loop.
 *   - search_recursive: narrows the search window with start/end
 *     parameters instead of copying or deleting elements.
 *
 * Both return the index of the first match, or -1 when the target
 * is absent.
 *
 * Compile:
 *   gcc -std=c11 -Wall -Wextra -Werror -o lab006 lab006.c
 */

#include <stddef.h>
#include <stdio.h>

/* Search numbers[0:length]. Return the index of the first match, or -1. */
int search_iterative(const int numbers[], int length, int target) {
    int index;

    for (index = 0; index < length; ++index) {
        if (numbers[index] == target) {
            return index;
        }
    }
    return -1;
}

/*
 * Search numbers[start:end] (end exclusive).
 *
 * The window is described by two indices, so the array itself is never
 * modified. An empty window (start >= end) means the target is absent.
 */
int search_recursive(const int numbers[], int target, int start, int end) {
    if (start >= end) {
        return -1;
    }
    if (numbers[start] == target) {
        return start;
    }
    return search_recursive(numbers, target, start + 1, end);
}

static void print_array(const int numbers[], int length) {
    int i;

    printf("array: [");
    for (i = 0; i < length; ++i) {
        printf("%s%d", (i == 0) ? "" : ", ", numbers[i]);
    }
    printf("]\n");
}

int main(void) {
    static const int numbers[] = {4, 8, 15, 16, 23, 42};
    const int length = (int)(sizeof(numbers) / sizeof(numbers[0]));
    static const struct {
        int target;
        int expected;
    } cases[] = {
        {4, 0},    /* first element      */
        {15, 2},   /* middle element     */
        {42, 5},   /* last element       */
        {99, -1},  /* absent             */
    };
    const int case_count = (int)(sizeof(cases) / sizeof(cases[0]));
    int failures = 0;
    int i;

    print_array(numbers, length);

    for (i = 0; i < case_count; ++i) {
        const int target = cases[i].target;
        const int expected = cases[i].expected;
        const int by_loop = search_iterative(numbers, length, target);
        const int by_recursion =
            search_recursive(numbers, target, 0, length);

        printf("target %2d -> iterative %2d, recursive %2d (expected %2d)\n",
               target, by_loop, by_recursion, expected);

        if (by_loop != expected || by_recursion != expected) {
            ++failures;
        }
    }

    /* An empty window must report "not found" without touching the array. */
    if (search_recursive(numbers, 4, 0, 0) != -1) {
        printf("FAIL empty window should return -1\n");
        ++failures;
    }

    if (failures != 0) {
        printf("%d check(s) failed\n", failures);
        return 1;
    }

    printf("all checks passed\n");
    return 0;
}
