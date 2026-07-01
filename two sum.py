#  two sum   leetcode question number is 1
def two_sum(num,target):
    for i in  range(len(num)):
        for j in range(i+1,len(num)):
            if(i!=j and num[i]+num[j]==target):
                return(i,j)
t=int(input("enter the target value"))
print(two_sum([2,3,4,6,7,8],t))


