// 20809607 scyls4 Lirui Sun
#include<stdio.h>

#define MAX_RECORDS 20

typedef struct {
    int id;
    int minutes;
    int charge; /* in cents */
} Record;

static int calculate_charge(int minutes) {
    int blocks = (minutes + 29) / 30;
    int charge = blocks * 150;
    if (charge > 1200) {
        charge = 1200;
    }
    return charge;
}

static int find_record(const Record records[], int count, int id) {
    for (int i = 0; i < count; i++) {
        if (records[i].id == id) {
            return i;
        }
    }
    return -1;
}

static void print_report(const Record records[], int count) {
    int total = 0;

    printf("ID Minutes Charge\n");
    for (int i = 0; i < count; i++) {
        printf("%d %d %d.%02d\n",
               records[i].id,
               records[i].minutes,
               records[i].charge / 100,
               records[i].charge % 100);
        total += records[i].charge;
    }
    printf("Total: CNY %d.%02d\n", total / 100, total % 100);
}

static int read_int(int *value) {
    if (scanf("%d", value) != 1) {
        printf("Input error.\n");
        return 0;
    }
    return 1;
}

int main(void) {
    int n;
    Record records[MAX_RECORDS];
    int count = 0;

    if (!read_int(&n)) {
        return 1;
    }

    if (n < 0 || n > 20) {
        printf("Invalid count.\n");
        return 1;
    }

    for (int i = 0; i < n; i++) {
        int id;
        int minutes;

        if (!read_int(&id)) {
            return 1;
        }
        if (!read_int(&minutes)) {
            return 1;
        }

        if (id < 1000 || id > 9999) {
            printf("Invalid ID.\n");
            return 1;
        }

        if (minutes < 1 || minutes > 600) {
            printf("Invalid duration.\n");
            return 1;
        }

        if (find_record(records, count, id) >= 0) {
            printf("Duplicate ID.\n");
            return 1;
        }

        records[count].id = id;
        records[count].minutes = minutes;
        records[count].charge = calculate_charge(minutes);
        count++;
    }

    print_report(records, count);

    while (1) {
        char command;

        if (scanf(" %c", &command) != 1) {
            printf("Input error.\n");
            return 1;
        }

        if (command == 'F') {
            int id;

            if (!read_int(&id)) {
                return 1;
            }

            if (id < 1000 || id > 9999) {
                printf("Invalid ID.\n");
                continue;
            }

            int index = find_record(records, count, id);
            if (index < 0) {
                printf("Not found.\n");
            } else {
                printf("Found: %d %d %d.%02d\n",
                       records[index].id,
                       records[index].minutes,
                       records[index].charge / 100,
                       records[index].charge % 100);
            }
        } else if (command == 'U') {
            int id;
            int minutes;

            if (!read_int(&id)) {
                return 1;
            }
            if (!read_int(&minutes)) {
                return 1;
            }

            if (id < 1000 || id > 9999) {
                printf("Invalid ID.\n");
                continue;
            }

            if (minutes < 1 || minutes > 600) {
                printf("Invalid duration.\n");
                continue;
            }

            int index = find_record(records, count, id);
            if (index < 0) {
                printf("Not found.\n");
                continue;
            }

            records[index].minutes = minutes;
            records[index].charge = calculate_charge(minutes);

            printf("Updated: %d %d %d.%02d\n",
                   records[index].id,
                   records[index].minutes,
                   records[index].charge / 100,
                   records[index].charge % 100);
        } else if (command == 'A') {
            int id;
            int minutes;

            if (!read_int(&id)) {
                return 1;
            }
            if (!read_int(&minutes)) {
                return 1;
            }

            if (id < 1000 || id > 9999) {
                printf("Invalid ID.\n");
                continue;
            }

            if (minutes < 1 || minutes > 600) {
                printf("Invalid duration.\n");
                continue;
            }

            if (find_record(records, count, id) >= 0) {
                printf("Duplicate ID.\n");
                continue;
            }

            if (count >= MAX_RECORDS) {
                printf("Capacity reached.\n");
                continue;
            }

            records[count].id = id;
            records[count].minutes = minutes;
            records[count].charge = calculate_charge(minutes);
            count++;

            printf("Added: %d %d %d.%02d\n",
                   records[count - 1].id,
                   records[count - 1].minutes,
                   records[count - 1].charge / 100,
                   records[count - 1].charge % 100);
        } else if (command == 'D') {
            int id;

            if (!read_int(&id)) {
                return 1;
            }

            if (id < 1000 || id > 9999) {
                printf("Invalid ID.\n");
                continue;
            }

            int index = find_record(records, count, id);
            if (index < 0) {
                printf("Not found.\n");
                continue;
            }

            printf("Deleted: %d\n", id);

            for (int i = index; i < count - 1; i++) {
                records[i] = records[i + 1];
            }
            count--;
        } else if (command == 'R') {
            print_report(records, count);
        } else if (command == 'Q') {
            printf("Goodbye.\n");
            return 0;
        } else if ((command >= 'A' && command <= 'Z') ||
                   (command >= 'a' && command <= 'z')) {
            printf("Invalid command.\n");
        } else {
            printf("Invalid command.\n");
        }
    }

    return 0;
}