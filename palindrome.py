#palindrome  

from turtle import right
orig=int(input("enter the number"))
rev=0
k=orig
while(k>0):
    d=k%10
    rev=rev*10+d
    k=k//10
print(rev)
if (orig==rev):
    print("palindrome")
else:
    print("not palindrome")