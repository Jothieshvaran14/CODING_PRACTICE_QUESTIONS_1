#include <stdio.h>
int main() 
{
 int n=6;
 scanf("%d",&n);
 int arr[n];
 for(int i=0;i<n;i++){
 scanf("%d",&arr[i]);
 }
 double mean,median,sum=0;
 int mode;
 
 // MEAN
 for(int i=0;i<n;i++){
 sum+=arr[i];
 }
 mean=sum/n;
 
 // SORTING THE ARRAY
 for(int i=0;i<n;i++){
 for(int j=i+1;j<n;j++){
 if(arr[j]<arr[i]){
 int temp=arr[i];
 arr[i]=arr[j];
 arr[j]=temp;
 }
 }
 }
 // MEDIAN 
 if(n%2==0)
 median = (arr[n/2-1]+arr[n/2])/2;
 else
 median = arr[n/2];
 
 // MODE
 int maxCount=0;
 for(int i=0;i<n;i++) {
 int count=0;
 for (int j=0;j<n;j++) {
 if(arr[j]==arr[i])
 count++; 
 }
 if(count>maxCount) {
 maxCount=count; 
 mode=arr[i]; 
 }
 }
 printf("MEAN: %.2f\n",mean);
 printf("MEDIAN: %.2f\n",median);
 printf("MODE: %d\n",mode);
}