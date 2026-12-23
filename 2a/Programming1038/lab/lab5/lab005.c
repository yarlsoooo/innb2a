// #include <stdio.h>

// void c(int n) { printf("c(%d)", n); }

// void b(int n) { printf("b(%d)", n); c(n + 1); printf("b-end"); }

// void a(int n) { 
//     printf("a(%d)", n); b(n * 2); c(n); printf("a-end"); }

// int main(void) { 
//     b(1);
//     printf("\n"); 
//     return 0; 
// }
// #include <stdio.h>

// int main(void)
// {
    
// int larger(int x, int y);
// double average(int x, int y);
// int cube(int n);

//     int a = 7, b = 4;
//     printf("Larger: %d\n", larger(a, b));
//     printf("Average: %.1f\n", average(a, b));
//     printf("Cube of 3: %d\n", cube(3));
//     return 0;
// }

// int larger(int x, int y)
// {
//     if (x > y) 
//     return x;
//     else return y;
// }

// double average(int x, int y)
// {
//     double avg = (x + y) / 2.0;
//     return avg;
// }

// int cube(int n)
// {
//     return n * n * n;
// }
// #include <stdio.h>

// void print_banner(){
//     for(int i=0;i<=21;i++){
//     printf("=");}
// }

// int max3(int a, int b, int c){
//     int max_val = a;
//     if(b > max_val){
//         max_val = b;
//     }
//     if(c > max_val){
//         max_val = c;
//     }
//     return max_val;
// }
// int min3(int a,int b, int c){
//     int min_val=a;
//     if(b < min_val){
//         min_val = b;
//     }
//     if(c < min_val){
//         min_val = c;
//     }
//     return min_val;
// }
// double average(int a, int b, int c){
//     return (a + b + c) / 3.00;
// }
// int is_even(int a){
//     return a % 2 == 0;  
// }
// int main(void){
//     int a, b, c;
//     void print_banner();
//     int max3(int a, int b, int c);
//     int min3(int a, int b, int c);
//     double average(int a, int b, int c);
//     int is_even(int a);
//     printf("Enter three integers: ");
//     scanf("%d %d %d",&a,&b,&c);
//     print_banner();
//     printf("Largest = %d, ", max3(a, b, c));
//     printf("smallest = %d\n", min3(a, b, c));
//     printf("Average = %.2f\n", average(a, b, c));
//     if (is_even(a)){
//     printf("%d is even\n", a);
//     } else {
//         printf("%d is odd\n", a);
//     }   
//     if (is_even(b)){
//     printf("%d is even\n", b);
//     } else {
//         printf("%d is odd\n", b);
//     }   
//     if (is_even(c)){
//     printf("%d is even\n", c);
//     } else {
//         printf("%d is odd\n", c);
//     }

//     return 0;
// }


// #include <stdio.h>

// void bump(int n)
// {
//     n = n + 1;
// }

// void bump_ptr(int *n)
// {
//     *n = *n + 1;
// }

// void reassign(int *p)
// {
//     int other = 100;
//     p = &other;
// }

// int main(void)
// {
//     int a = 5, b = 5, c = 5;
//     bump(a);
//     bump_ptr(&b);
//     bump_ptr(&b);
//     reassign(&c);
//     printf("%d %d %d\n", a, b, c);
//     return 0;
// }
// //5 7 5 

// #include<stdio.h>
// void swap(int* a,int*b){
//     int temp;
//     temp=*a;
//     *a=*b;
//     *b=temp;
// }
// void sort3(int*a,int*b,int*c){
//     void swap(int* a,int*b);
//     if(*a>*b){
//         swap(a,b);
//     }
//     if(*a>*c){
//         swap(a,c);
//     }
//     if(*b>*c){
//         swap(b,c);
//     }
// }
// int main(void){
//     void swap(int* a,int*b);
//     void sort3(int*a,int*b,int*c);
//     int a,b,c;
//     printf("Enter three integers:");
//     scanf("%d %d %d", &a, &b, &c);
//     printf("Before: x = %d y = %d z = %d\n", a, b, c);
//     sort3(&a,&b,&c);
//     printf("After: x = %d y = %d z = %d\n", a, b, c);
//     return 0;

// }

// #include <stdio.h>
// int safe_divide(int num, int den, int *quot, int *rem)
// {
//     if (den==0){
//         return 0;
//     }
//     else{
//     *quot=num / den;
//     *rem=num % den;
//     return 1;}
    
// }
// void time_split(int total, int *h, int *m, int *s){
//     *h=total/3600;
//     *m=(total%3600)/60;
//     *s=total%60;
// }

// int main(void){
//     int safe_divide(int num, int den, int *quot, int *rem);
//     void time_split(int total, int *h, int *m, int *s);

//     int a,b,c,d,s;
//     int i,j,k;
//     printf("Enter a numerator and a denominator: ");
//     scanf("%d %d", &a,&b);
//     if (safe_divide(a,b,&c,&d)){
//     printf("%d / %d = %d remainder %d\n",a,b,c,d);}
//     else{
//         printf("Error: Division by zero\n");
//     }
//     printf("Enter a number of seconds: ");
//     scanf("%d",&s);
//     time_split(s,&i,&k,&j);
//     printf("%d seconds = %02d:%02d:%02d\n", s, i, k, j);
//     return 0;
// }

#include <stdio.h> 
  
int count = 10; 
  
void show(void) 
{ 
    int count = 5; 
    count++; 
    printf("show: %d\n", count); 
} 
  
void tick(void) 
{ 
    static int calls = 0; 
    int fresh = 0; 
  
    calls++; 
    fresh++; 
    count += calls; 
    printf("tick: calls=%d fresh=%d count=%d\n", calls, fresh, count); 
} 
  
int main(void) 
{ 
    show(); 
    tick(); 
    tick(); 
    show(); 
    tick(); 
    printf("main: %d\n", count); 
    { 
        int count = 99; 
        printf("block: %d\n", count); 
    } 
    printf("end: %d\n", count); 
    return 0; 
} 