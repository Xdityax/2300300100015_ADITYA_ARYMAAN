#frequency of the elements in the list by using the map function 
'''def count_map(x):
    if len(x) == 0:
        return {}   
    count = {}
    for i in x:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1    
    return count

x = [2, 3, 1, 2, 3, 4, 2, 3, 1, 7, 8, 9 ]'''

# you havve an array of n integers and target sum is 11  i don't have to use the for loop  done by usig map function
'''def target_sum(x, target):
    seen = set()

    def check(num):
        if target - num in seen:
            print((target - num, num))
        seen.add(num)

    list(map(check, x))

# Example
arr = [2, 7, 4, 9, 5, 6]
target_sum(arr, 11)

'''
#you have an array and 
def target_sum(arr, target):
    lookup = {}

    def check(item):
        i, num = item

        if target - num in lookup:
            return (lookup[target - num], i)

        lookup[num] = i
        return None

    return next(filter(None, map(check, enumerate(arr))), None)

print(target_sum([2, 7, 11, 15], 9))