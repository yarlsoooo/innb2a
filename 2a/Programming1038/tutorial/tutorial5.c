#include<stdio.h>
#include<string.h>
int searching(int *arr,int length,int a){

    for(int i=0;i<length;i++){
    if(arr[i]==a){
        printf("Element found at index %d\n",i);
        return a;
    }
}
return -1; 
}

int searching_recursive(int *arr, int start,int end, int a){
    if(start>end){
        printf("not find");
        return 0;}
    else if (arr[start]==a)
    return start;
    else
    return(searching_recursive(*arr,start+1,end,a));

}

int check(char input){
    if (input<='a' && input>='z'){
    printf("input invalid");
    return 0;
    }
}

int searching_string(char *a, int size)
{
    int won;
    int lives=5;
    char copy_a[64];
    memset(copy_a, '_', sizeof(copy_a) - 1);
    copy_a[sizeof(copy_a) - 1] = '\0';
    
    char input[64];
    printf("");
    fgets(input,sizeof(input),stdin);
    char copy_b[64]=0;
    strcpy(copy_b,copy_a);
    
    if(islower(input)!=1){
        printf("input invalid");
        return 0;}
    else if (strlen(input)==1){
        for(int i=0;i<=size;i++){
        if (input!=a[i])
        {copy_a[i]="_";
        printf("_");}
        
        copy_a[i]=input;
        puts(input);
        }
    }
    else {
            if (strcmp(input, a) == 0)
                won = 1;
            else
                lives--;
        }

    if (won) {
    printf("Correct!\n");
    return;
    }
    if (lives == 0) {
        printf("Out of lives! The word was: %s\n", a);
        return;
    }

}

static void read_line(char *a, int size)
{
    if (fgets(a, size, stdin) == NULL) {
        a[0] = '\0';
        return;
    }
    long long len = strlen(a);
    if (len > 0 && a[len - 1] == '\n')
        a[len - 1] = '\0';
}


