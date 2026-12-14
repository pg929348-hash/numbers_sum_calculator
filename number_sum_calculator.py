
     
try:
    p=0
    n=int(input("enter the number until the number where you the sum:"))
    for i in range(1,n+1):
        p+=i
    print(p)   
except ValueError:
    print("only  numbers  are allowed")
    
