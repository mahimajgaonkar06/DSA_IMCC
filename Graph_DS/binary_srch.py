arr=[5,9,17,23,25,45,59,63,71,89]

low=arr[0]
high=len(arr)-1


key=int(input("Enter num to be found:"))

while low<=high:
    mid=(low+high)//2
    if key==arr[mid]:
        print("element found")
        break
    elif key>arr[mid]:
        low=mid+1
    else:
        high=mid-1

else:
    print("Element not found")