def min_flips(arr):
    flips = 0
    for i in range(1, len(arr)):
        if arr[i] != arr[i-1]:
            if arr[i] != arr[0]:
                flips += 1
    return flips

arr = [0, 1, 1, 0, 0, 0, 1, 1]
result = min_flips(arr)
print("Minimum number of flips: ",result)
