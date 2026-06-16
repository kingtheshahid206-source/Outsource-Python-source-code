array={22,66,3,22,87,99}
linear_search=87
def linear_search(array,linear_search):
    for i in range(len(array)):
        if array[i]==linear_search:
            return i
    return -1
result=linear_search(array,linear_search)
if result==-1:
    print("Element not found in the array")
else:
    print("Element found at index:",result)