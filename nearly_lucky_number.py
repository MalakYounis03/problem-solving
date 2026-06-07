n=int(input())
lucky_digits = {'4', '7'}
count = sum(1 for digit in str(n) if digit in lucky_digits)
if count == 4 or count == 7:
    print("YES")
else:    print("NO")