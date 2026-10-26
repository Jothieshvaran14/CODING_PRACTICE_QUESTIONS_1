#include<stdio.h>
#include<stdlib.h>
void push();
void pop();
struct node{
    int val;
    struct node* next;
};
struct node* head;
int main(){
    int choice=0;
    while(choice!=3){
         printf("Enter an choice:");
        printf("1.Push,2.pop,3.exit:");
        scanf("%d",&choice);
        switch(choice){
            case 1:
            {
            push();
            break;
            }
            case 2:
            {
            pop();
            break;
            }
            case 3:
            {
            printf("Exiting...");
            break;
            }
            default:
            {
            printf("Enter Valid Exp...");
             break;
            }
        };
    }

}
void push()
{
    int val;
    struct node* ptr=(struct node*)malloc(sizeof(struct node));
    if (ptr==NULL){
        printf("Cannot push");
    }
    else{
        printf("Entre the element:");
        scanf("%d",&val);
        if (head==NULL){
            ptr->val=val;
            ptr->next=NULL;
            head=ptr;
        }
        else{
            ptr->val=val;
            ptr->next=head;
            head=ptr;
        }
         printf("PUSHED");
    }
   
}
void pop(){
    int item;
    struct node* ptr;
    if (head==NULL){
        printf("UNDERFLOW");
    }
    else{
        item=head->val;
        ptr=head;
        head=head->next;
        free(ptr);
        printf("Pushed %d",item);
    }
}