nums = [64, 34, 25, 12, 22, 11, 90]
n = len(nums)
for i in range(n):
    isSwap=False
    for j in range(n - i - 1):
        if nums[j] > nums[j + 1]:
            temp =nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp
            isSwap=True
    if not isSwap:
        break

print(nums)