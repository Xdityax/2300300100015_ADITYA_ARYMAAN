# Q1: Write a Python program to calculate the sum of all elements by using a sliding window of size k.
def sliding_window_sum(arr, k):
    if k > len(arr):
        return []

    window_sum = sum(arr[:k])
    sums = [window_sum]

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        sums.append(window_sum)
    return sums

k = int(input("Enter the size of the sliding window: "))
arr = list(map(int, input("Enter the array elements separated by space: ").split()))
result = sliding_window_sum(arr, k)
print(result) 



