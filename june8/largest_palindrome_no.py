#Largest palindrome number: Return the largest palindromic integer (in the form of a string) that can be formed using digits taken from num. It should not contain leading zeroes.
def largestPalindromic(self, num: str) -> str:
    count = [0] * 10
    for c in num:
        count[ord(c) - ord('0')] += 1

    result = []
    for i in range(9, -1, -1):
        if count[i] % 2 == 0:
            result.append(str(i) * (count[i] // 2))
        else:
            result.append(str(i) * (count[i] // 2))
            if not result[-1].startswith('0'):
                result.append(str(i))

    return ''.join(result) + ''.join(result[-2::-1])

