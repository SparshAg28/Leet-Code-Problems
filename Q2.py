#problem 67: Add Binary

a=input("Kindly enter binary no1: ")
b=input("Kindly enter binary no2: ")
if len(a)<len(b):
    a,b=b,a
b=((len(a)-len(b))*('0'))+b
r=0
c=""
for i in range(-1,-len(a)-1,-1):
    if r+int(a[i])+int(b[i])==0:
        r=0
        c='0'+c
    elif r+int(a[i])+int(b[i])==1:
        r=0
        c='1'+c
    elif r+int(a[i])+int(b[i])==2:
        r=1
        c='0'+c
    elif r+int(a[i])+int(b[i])==3:
        r=1
        c='1'+c
if r!=0:
    c=str(r)+c

print(c)
