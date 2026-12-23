#include <stdio.h>

int main(){
    float a;
    float b;
    float c;
    scanf("%f", &a);
    scanf("%f", &b);
    c = (a*a + b*b)*0.5;
    printf("%f", c);
    return 0;
}

int main(void){
    int a;
    scanf("%d", &a);
    if (a<0){
        printf("Not a valid wind speed");
    }
    else if (a<=62){
        printf("Tropical Depression");
    }
    else if (a<=118){
        printf("Tropical Storm");
    }
    else if (a<=156){
        printf("Typhoon");
    }
    else if (a<=192){
        printf("Very Strong Typhoon");
    }
    else{
        printf("Violent Typhoon");
    }
    
}

int main(){
    printf("number\tsquare\tcube\n");

    for (int i=0; i<=10; i++){
        printf("%d\t%d\t%d\n", i, i*i, i*i*i);
    }
    return 0;
}

int main(){
    int a;
    int hour;
    int minute;
    int second;
    scanf("%d", &a);
    hour=a/3600;
    minute=(a%3600)/60;
    second=a%60;
    printf("Time: %d:%d:%d\n", hour, minute, second);
    return 0;
}

int main(){
    int a;
    scanf("%d", &a);
    for (int i=0;i<5;i++){
        printf("%d   ", a%10);
        a/=10;
    }
    return 0;
}

int main(){
    for(int j=0;j<8;j++){ 
        if (j%2==0){
            printf(" ");
        }   
        for (int i=0;i<8;i++){
            printf("* ");
        }
        printf("\n");
    }
    return 0;
}