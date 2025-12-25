def RB(n):
    if n==0:
        print("Reversed number is 0.") 
    #number of bits
    x=0
    y=n
    while y>0:
        y>>=1
        x+=1 
    #reverse
    nr=0
    while x>0:
        nr=(nr<<1)|(n&1)
        n>>=1
        x-=1
    print(f"Reversed number is {nr}.")
n=int(input("Enter number:"))
RB(n)