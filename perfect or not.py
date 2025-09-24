num = int(input("Enter a number:"))
i = 1
s=0
while i<=num//2:
    if num%i ==0:
        s+=i
    i+=1
if num == s:
    print("Perfect number")
else:
    print("Not a perfect number")
        
