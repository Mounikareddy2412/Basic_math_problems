n=252
def palindrome(n):
    sum=0
    temp=n
    while(n>0):
        rev=n%10
        sum=sum*10+rev
        n=n//10
    return sum==temp
print(palindrome(n))