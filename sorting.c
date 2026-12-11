#include <stdio.h>
#include <stdlib.h>

void selection (int arr[],int n) {
    for (int i = 0; i < n - 1; i++){
        int small = i;
        for (int j = i + 1; j < n ; j++){
            if (arr[small] > arr[j])
            {
                small = j;
            }
        }
        if (arr[small] != arr[i]){
            int temp = arr[small];
            arr[small] = arr[i];
            arr[i] = temp;
        }
    }
}

void bubble (int a[],int n) {
    for(int i=0; i<n-1; i++){
        for(int j=0; j<n-1-i; j++){
            if(a[j]>a[j+1]){
                int temp = a[j+1];
                a[j+1] = a[j];
                a[j] = temp;
            }
        }
    }
}

void insertion (int arr[],int n) {
    for(int i=1; i<n; i++){
        int curr = arr[i];
        int prev = i - 1;
        while(prev >= 0 && arr[prev] > curr){
            arr[prev + 1] = arr[prev];
            prev--;
        }
        arr[prev + 1] = curr;
    }
}

void Merge (int arr[], int start, int mid, int end) {
    int leftsize = mid - start + 1;
    int rightsize = end - mid;

    int leftarray[leftsize];
    int rightarray[rightsize];
    //copy data to left array
    for(int i=0; i<leftsize; i++){
        leftarray[i] = arr[start+i];
    }
    //copy data to right array
    for(int i=0; i<rightsize; i++){
        rightarray[i] = arr[mid+1+i];
    }
    int i = 0;
    int j = 0;
    int index = start;

    while(i<leftsize && j<rightsize){
        if(leftarray[i] <= rightarray[j]){
            arr[index] = leftarray[i];
            i++;
        } else {
            arr[index] = rightarray[j];
            j++;
        }
        index++;
    }
    //copy reamining elements of leftarray
    while(i < leftsize){
        arr[index] = leftarray[i];
        i++;
        index++;
    }
    //copy reamining elements of rightarray
    while(j < rightsize){
        arr[index] = rightarray[j];
        j++;
        index++;
    }
}

void MergeSort (int arr[], int start, int end) {
    if(start < end){
        int mid = start + (end - start)/2;

        //left array
        MergeSort(arr,start,mid);
        //right array
        MergeSort(arr,mid+1,end);
        //merge both array
        Merge(arr,start,mid,end);
    }
}


int main () {

    //initialization
    int size,i,choose,list[50];
    //user input section

    printf(" '1' for Selection Sort.\n '2' for Bubble Sort.\n '3' for Insertion Sort.\n '4' for Merge Sort.\n choose only one option: ");
    scanf("%d",&choose);

    printf("Enter number of element: ");
    scanf("%d",&size);

    for(i=0; i<size; i++) {
        printf("Enter array element: ");
        scanf("%d",&list[i]);
    }
    // printing array before sorting
    printf("Unsorted array: ");
    for(i=0; i<size; i++) {
        printf("%d ",list[i]);
    }
    if (choose == 1){
        selection(list,size);
        printf("\nProcessing with Selection Sort");
    }
    else if (choose == 2){
        bubble(list,size);
        printf("\nProcessing with Bubble Sort");
    }
    else if (choose == 3){
        insertion(list,size);
        printf("\nProcessing with Insertion Sort");
    }
    else if (choose == 4){
        MergeSort(list,0,size-1);
        printf("\nProcessing with Merge Sort");
    }
    else{
        printf("wrong input");
    }

    //printing array after sort
    printf("\nSorted array: ");
    for(i=0; i<size; i++) {
        printf("%d ",list[i]);
    }

    return 0;
}
