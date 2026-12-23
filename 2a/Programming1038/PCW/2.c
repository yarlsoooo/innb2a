// 20809607 scyls4 Lirui Sun
#include <stdio.h>

#define MAX_RECORDS 20
#define MIN_ID 1000
#define MAX_ID 9999
#define MIN_MINUTES 1
#define MAX_MINUTES 600
#define CENTS_PER_BLOCK 150
#define MAX_CENTS 1200

/* One bicycle rental record. */
struct Record//Rd
{
    int id;
    int minutes;
};

/* Read one integer. On end of input, print the error and return 0. */
int read_int(int *value)//input_int
{
    if (scanf("%d", value) != 1)
    {
        printf("Input error.\n");
        return 0;
    }
    return 1;
}

/* Read one command. A command is a single letter, so it is read as a
   word and only its first character is used. Spaces, tabs and newlines
   separate the items and are skipped. At the end of the input, print
   the error and return 0. */
int read_command(char *command)
{
    char word[100];

    if (scanf("%s", word) != 1)
    {
        printf("Input error.\n");
        return 0;
    }
    *command = word[0];
    return 1;
}

/* Charge in cents: 150 per started 30 minutes, at most 1200. */
int charge_of(int minutes)//charge
{
    int blocks = 0;
    int charge = 0;

    blocks = (minutes + 29) / 30;
    charge = blocks * CENTS_PER_BLOCK;
    if (charge > MAX_CENTS)
    {
        charge = MAX_CENTS;
    }
    return charge;
}

/* Print an amount of cents in CNY, for example 150 becomes 1.50.
   The amount is split into yuan and fen, so only %d is needed. */
void print_charge(int cents)
{
    int yuan = 0;
    int fen = 0;

    yuan = cents / 100;
    fen = cents % 100;
    printf("%d.", yuan);
    if (fen < 10)
    {
        printf("0");
    }
    printf("%d", fen);
}

/* Print one record line without a label: id minutes charge. */
void print_records(int id, int minutes)
{
    printf("%d %d ", id, minutes);
    print_charge(charge_of(minutes));
    printf("\n");
}

/* Return the position of id, or -1 when it is not stored. */
int find(struct Rd records[], int count, int id)
{
    int i = 0;

    for (i = 0; i < count; i++)
    {
        if (records[i].id == id)
        {
            return i;
        }
    }
    return -1;
}

/* Print the report: header, one line per record, then the total. */
void print_report(struct Record records[], int count)
{
    int i = 0;
    int total = 0;

    printf("ID Minutes Charge\n");
    for (i = 0; i < count; i++)
    {
        print_records(records[i].id, records[i].minutes);
        total = total + charge_of(records[i].minutes);
    }
    printf("Total: CNY ");
    print_charge(total);
    printf("\n");
}

int main(void)
{
    struct Record records[MAX_RECORDS];
    int count = 0;
    int done = 0;
    int n = 0;
    int i = 0;
    int id = 0;
    int minutes = 0;
    int index = 0;
    char command = ' ';

    /* Number of records to read first. */
    if (!read_int(&n))
    {
        return 1;
    }
    if (n < 0 || n > MAX_RECORDS)
    {
        printf("Invalid count.\n");
        return 1;
    }

    /* Read the initial records; stop at the first invalid one. */
    for (i = 0; i < n; i++)
    {
        if (!read_int(&id))
        {
            return 1;
        }
        if (!read_int(&minutes))
        {
            return 1;
        }
        if (id < MIN_ID || id > MAX_ID)
        {
            printf("Invalid ID.\n");
            return 1;
        }
        if (minutes < MIN_MINUTES || minutes > MAX_MINUTES)
        {
            printf("Invalid duration.\n");
            return 1;
        }
        if (find(records, count, id) >= 0)
        {
            printf("Duplicate ID.\n");
            return 1;
        }
        records[count].id = id;
        records[count].minutes = minutes;
        count++;
    }

    print_report(records, count);

    /* Read and handle one command per iteration until Q. */
    while (done == 0)
    {
        if (!read_command(&command))
        {
            return 1;
        }

        if (command == 'F')
        {
            if (!read_int(&id))
            {
                return 1;
            }
            if (id < MIN_ID || id > MAX_ID)
            {
                printf("Invalid ID.\n");
            }
            else
            {
                index = find(records, count, id);
                if (index < 0)
                {
                    printf("Not found.\n");
                }
                else
                {
                    printf("Found: ");
                    print_records(records[index].id, records[index].minutes);
                }
            }
        }
        else if (command == 'U')
        {
            if (!read_int(&id))
            {
                return 1;
            }
            if (!read_int(&minutes))
            {
                return 1;
            }
            if (id < MIN_ID || id > MAX_ID)
            {
                printf("Invalid ID.\n");
            }
            else if (minutes < MIN_MINUTES || minutes > MAX_MINUTES)
            {
                printf("Invalid duration.\n");
            }
            else
            {
                index = find(records, count, id);
                if (index < 0)
                {
                    printf("Not found.\n");
                }
                else
                {
                    records[index].minutes = minutes;
                    printf("Updated: ");
                    print_records(records[index].id, records[index].minutes);
                }
            }
        }
        else if (command == 'A')
        {
            if (!read_int(&id))
            {
                return 1;
            }
            if (!read_int(&minutes))
            {
                return 1;
            }
            if (id < MIN_ID || id > MAX_ID)
            {
                printf("Invalid ID.\n");
            }
            else if (minutes < MIN_MINUTES || minutes > MAX_MINUTES)
            {
                printf("Invalid duration.\n");
            }
            else if (find(records, count, id) >= 0)
            {
                printf("Duplicate ID.\n");
            }
            else if (count >= MAX_RECORDS)
            {
                printf("Capacity reached.\n");
            }
            else
            {
                records[count].id = id;
                records[count].minutes = minutes;
                count++;
                printf("Added: ");
                print_records(records[count - 1].id, records[count - 1].minutes);
            }
        }
        else if (command == 'D')
        {
            if (!read_int(&id))
            {
                return 1;
            }
            if (id < MIN_ID || id > MAX_ID)
            {
                printf("Invalid ID.\n");
            }
            else
            {
                index = find(records, count, id);
                if (index < 0)
                {
                    printf("Not found.\n");
                }
                else
                {
                    printf("Deleted: %d\n", id);
                    for (i = index; i + 1 < count; i++)
                    {
                        records[i].id = records[i + 1].id;
                        records[i].minutes = records[i + 1].minutes;
                    }
                    count--;
                }
            }
        }
        else if (command == 'R')
        {
            print_report(records, count);
        }
        else if (command == 'Q')
        {
            printf("Goodbye.\n");
            done = 1;
        }
        else
        {
            printf("Invalid command.\n");
        }
    }

    return 0;
}
