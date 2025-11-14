"""n1=12
n2=9
gcd=1
for i in range(1,min(n1,n2)):
    if(n1%i==0 and  n2%i==0):
        gcd=i
print(gcd)"""
def gcd(n1,n2):
    while(n2!=0):
        n1,n2=n2,n1%n2
    return n1
print(gcd(9,12))

