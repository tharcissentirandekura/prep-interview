def bubbleSort(arr):
    n = len(arr)
    for i in range(0,n):
        for j in range(0,n - i - 1):
            print(j,arr)
            if arr[j] > arr[j + 1]:
                print(arr[j],arr[j+1])
                arr[j],arr[j+1] = arr[j + 1],arr[j]
           
def selectionSort(arr):
    n = len(arr)
    for i in range(0,n):
        minIndex = i
        for j in range(i,n):
            if arr[j] < arr[minIndex]:
                minIndex = j
        # swap
        arr[i],arr[minIndex] = arr[minIndex],arr[i]
    return arr
arr = [1,90,5,3,8,4,6,0]
print(selectionSort(arr))