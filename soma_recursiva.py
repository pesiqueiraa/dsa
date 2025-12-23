arr = [1,5,2,3,45]

def sum(arr):
    if arr == []:
        return 0
    return arr[0] + sum(arr[1:])

def count(arr):
    if arr == []:
        return 0
    return 1 + count(arr[1:])
arr = [1,5,2,3,45]

        
def max_value(arr):
    if len(arr) == 2:
        return arr[0] if arr[0] > arr[1] else arr[1]    
    sub_max = max_value(arr[1:])
    return arr[0] if arr[0] > sub_max else sub_max

print(sum(arr))
print(count(arr))
print(max_value(arr))