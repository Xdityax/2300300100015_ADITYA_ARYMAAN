'''heck it is string is palindrome or not by two pointer
a = "abccba"
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]
if is_palindrome(a):
    print("it is palindrome")
else:
    print("it is not palindrome")
'''
'''
count = 0
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]
for i in range(1, 1000):
    if is_palindrome(str(i)):
        count += 1
print(count)'''
# we have to find the the value of a and b  n=<10pow(5) and a+b=n and b%12==0
n = int(input())
a = 0
b = 0
for i in range(n + 1):
    a=i
    b= n - i
    if b%12== 0:
        print(a, b)
        break
    


