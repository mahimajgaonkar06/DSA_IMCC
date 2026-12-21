# def partition(arr,low,high):
#     pivot=arr[low]
#     i=arr[low]
#     j=high
    
#     while(i<=j and arr[i]<=pivot):
#         i+=1
#         while(j>pivot):
#         j-=1
#         if i>j:
#             break
#         arr[i],arr[j]=arr[j],arr[i]

#     arr[low],arr[j]=arr[j],arr[low]