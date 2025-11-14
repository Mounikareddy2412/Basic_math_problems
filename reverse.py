n=123
sum=0
while(n>0):
    rev=n%10
    sum=sum*10+rev
    n=n//10
print(sum)