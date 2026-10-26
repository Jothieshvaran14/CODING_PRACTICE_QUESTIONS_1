#include<stdio.h>
#include<conio.h>
void main()
{
    int a[10],i,n,m,c=0,high,low,mid;
    printf("Enter the size of an array");
    scanf("%d",&n);
    printf("Enter the elements in asscending order");
    for(i=0;i<n;i++){
        scanf("%d",&a[i]);
    }
    printf("Enter the No. to be searched");
    scanf("%d",&m);
    low=0,high=n-1;
    while(low<=high){
        mid=(low+high)/2;
        if (m==a[mid]){
            c=1;
            break;
        }
        else if(m<a[mid]){
            high=mid-1;
        }
        else{
            low=mid+1;
        }
    }
    if(c==0)
    printf("The no. is not found");
    else
    printf("The no. is found");
    getch();
}