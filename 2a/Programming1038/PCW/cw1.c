//20809607 scyls4 Lirui Sun
#include <stdio.h>
struct Rd{
    int id;
    int min;
};
int input_int(int *value){
    if (scanf("%d",value)!=1){
    printf("Input error.\n");
    return 0;}
    return 1;
}//读一个整数并判断有没有读取成功

int input_command(char *command){
    char word[100];
    if (scanf("%s",word)!=1){
    printf("Input error.\n");
    return 0;}
    *command=word[0];
    return 1;

}//读一个命令字母

int charge (int min){
    int block=0;
    int charge=0;
    block=(min+29)/30;
    charge=block*150;
    if(charge>1200){
        return 1200;
    }
    return charge;
}//收费 分为单位 超额按1200计算[R05]
 
void print_charge(int cents)
{   int yuan = 0;
    int fen = 0;

    yuan=cents/100;
    fen=cents%100;
    printf("%d.", yuan);
    if (fen < 10)
        printf("0");
    printf("%d", fen);
}//打印收费

void print_records(int id, int min){
     printf("%d %d ",id,min);
    print_charge(charge(min));
    printf("\n");
}

int find(struct Rd records[],int count, int id){
    int i=0;
    for(i=0;i<count;i++){
        if(records[i].id==id)
        return i;
    }
    return -1;
}

void print_report(struct Rd records[],int count){
    int i=0;
    int total=0;
    printf("ID Minutes Charge\n");
    for(i=0;i<count;i++){
        print_records(records[i].id, records[i].min);
        total = total + charge(records[i].min);
    }
    printf("Total: CNY ");
    print_charge(total);
    printf("\n");
}

int main(){
    struct Rd records[20];
    int count=0;
    int done=0;
    int n=0;
    int id=0;
    int min=0;
    int index=0;
    char command=' ';

    if(input_int(&n)==0)
    return 1;
    if(n<0||n>20){
        printf("Invalid count.\n");
        return 1;
    }
    for(int i=0;i<n;i++){
        if(input_int(&id)==0||input_int(&min)==0)
        return 1;
        if(id<1000||id>9999){
            printf("Invalid ID.\n");
            return 1;
        }
        if(min<1||min>600){
            printf("Invalid duration.\n");
            return 1;
        }
        if(find(records,count,id)>=0){
            printf("Duplicate ID.\n");
            return 1;
        }
        records[count].id=id;
        records[count].min=min;
        count++;
    }
    print_report(records, count);
    
    while(done==0){
        if(input_command(&command)==0)
            return 1;
        if(command=='F'){
            if(input_int(&id)==0)
            return 1;

            if(id<1000||id>9999)
            printf("Invalid ID.\n");
            else{
                index=find(records,count,id);
                if(index<0)
                printf("Not found.\n");
                else{
                    printf("Found: ");
                    print_records(records[index].id, records[index].min);
                }
                
            }
        
    }
    else if(command=='U'){
        if(input_int(&id)==0||input_int(&min)==0)
        return 1;
        if(id<1000||id>9999)
        printf("Invalid ID.\n");
        else if (min<1||min>600)
            printf("Invalid duration.\n");
        else{
            index=find(records,count,id);
            if(index<0)
            printf("Not found.\n");
            else{
                records[index].min=min;
                printf("Updated: ");
                print_records(records[index].id,records[index].min);
            }
        }
        
    }
    else if (command=='A'){
        if(input_int(&id)==0||input_int(&min)==0)
        return 1;
        if(id<1000||id>9999)
        printf("Invalid ID.\n");
        else if (min<1||min>600)
            printf("Invalid duration.\n");
        else if(find(records,count,id)>=0)
        printf("Duplicate ID.\n");
        else if(count>=20)
        printf("Capacity reached.\n");
        else{
            records[count].id=id;
            records[count].min=min;
            count++;
            printf("Added: ");
            print_records(records[count-1].id,records[count-1].min);

        }}
        
        
        else if(command=='D'){
            if(input_int(&id)==0)
            return 1;
            if(id<1000||id>9999)
            printf("Invalid ID.\n");
            else{
                index=find(records,count,id);
                if(index<0)
                printf("Not found.\n");
                else{
                    printf("Deleted: %d\n",id);
                    for(int i=index;i+1<count;i++){
                        records[i].id=records[i+1].id;
                        records[i].min=records[i+1].min;
                    }
                    count--;
                }
            }
        }
        else if(command=='R')
        {print_report(records,count);}
        else if(command=='Q'){
            printf("Goodbye.\n");
            done=1;
        }
        else
        printf("Invalid command.\n");
    }
    return 0;   
}

