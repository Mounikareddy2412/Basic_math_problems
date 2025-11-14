"""n=370
count=0
temp=n
while(n>0):
    count=count+1
    n=n//10
sum=0
n=temp
while(n>0):
    rev=n%10
    sum=rev**count+sum
    n=n//10
if(sum==temp):
    print("it is an armstrong")
else:
    print("it is not an armstrong")"""
def armstrong(n):
    count=len(str(n))
    sum=0
    temp=n
    while(n>0):
        rev=n%10
        sum=rev**count+sum
        n=n//10
    return temp==sum
print(armstrong(153))


