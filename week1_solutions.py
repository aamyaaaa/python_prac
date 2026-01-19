#assignment 2

#q1
salary = int(input("What is your salary?"))
if salary<30000:
    print((salary*5)/100)
elif salary > 30000 and salary< 70000:
    print((salary*15)/100)
elif salary>70000:
    print((salary*25)/100)


#q2
a = int(input("num1"))
b = int(input("num2"))
for i in range(a,b+1):
    if(i%2==0):
        print(i)

#q3
a = int(input("num"))
while(a>0):
    b=a%10
    a = a//10
    print(b)

# #q4
a = int(input("num"))
count =0
while(a>0):
    a = a//10
    count = count +1

print(count)

#q5
a = int(input("num"))
sum =0
while(a>0):
    b = a%10
    a = a//10
    sum = sum+b
print(sum)

#q6
for i in range(1,101):
    if(i%3==0 and i%5==0):
        print(i)

#q7
abc = 1
while(abc==1):
    resp = input("num/quit")
    if resp == "quit":
        break
    if int(resp) < 0:
        print("negative")
    elif int(resp) > 0:
        print("positive")

#q8
def calculator(a,b,operation):
    if operation == "+":
        print(a+b)
    elif operation == "-":
        print(a-b)
    elif operation == "*":
        print(a*b)
    elif operation == "/":
        print(a/b)
calculator(4,5,"-")
calculator(4,5,"+")  
calculator(4,5,"*")
calculator(4,5,"/")

#q9
def is_prime(n):
    if(n==2):
        print("true")
    if(n%2==0):
        print("false")
        return
    for i in range (3,n,2):
        if(n%i==0):
            print("false")
            return
    print("true")
is_prime(17)

#q10
guess = int(input("what's your guess?"))
special = 25
if guess<special:
    print("too low")
elif guess>special:
    print("too high")
elif guess==special:
    print("correct!")
    