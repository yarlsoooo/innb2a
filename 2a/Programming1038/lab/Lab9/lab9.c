#include<stdio.h>
typedef struct def{
    struct Node *pre;
    int data;
    struct Node *next;
}Node;

Node *dll_next_element(Node *p){
    return p->next;}

Node *dll_prev_element(Node *p){
    return p->pre;
}

typedef struct def{
    Node *top;
}stack;

typedef struct def{
    Node *top;
    Node *tail;
}queue;

Node *stack_create(){
    stack* create=(stack*)malloc(sizeof(stack));
    if (create==NULL)
        return -1;
    create->top=NULL;
    return create; 
}

int stack_push(stack* s,int i){
    if (s==NULL){
        return -1;
    }
    Node* t=(Node*)malloc(sizeof(Node));
    if (t==NULL){
        return -1;
    }
    t->data=i;
    t->next=s->top;
    s->top=t;
    return 0;
}

int stack_pop(stack*s){
    if(s==NULL){
        return -1;
    }

    Node *t=s->top;
    int value=t->data;
    s->top=s->top->next;
    if(s->top!=NULL){
        s->top->pre=NULL;
    }
    free(t);
    return(value);
}

queue* queue_create(){
    queue *q=(queue*)malloc(sizeof(queue));
    q->top=NULL;
    q->tail=NULL;
    return q;
}

int queue_enqueue(queue* q,int i){
    if(q==NULL){
        return -1;
    }
    Node* n=(Node*)malloc(sizeof(Node));

    if (n==NULL){
        return -1;
    }
    n->data=i;
    n->next=NULL;
    if(q->tail==NULL){
        q->top=n;
        q->tail=n;
    }

    n->pre=q->tail->next;

    q->tail=n;
    return 0;
}

int queue_dequeue(queue* q){
    if(q==NULL||q->top==NULL){
        return -1;
    }
    Node* t=q->top;
    int i=t->data;
    q->top=q->top->next;
    free(t);
    return i;
}
int main(){

}