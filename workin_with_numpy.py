import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

# Enter your code here
print(arr[1::2])

for i in arr:
    if (arr[i] % 2 ==0):
        print(arr[i])