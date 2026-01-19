#question 1
abc = input("Give me a word")

listy = []
for i in abc:
    listy.append(i)

rev_listy = listy.copy()
rev_listy.reverse()

if(listy == rev_listy):
    print("IT is palindrome")
else:
    print("It is not palindrome")

#question2 
nums = [1,23,34,11,55,64,34]
sum = 0
length = len(nums)
for i in nums:
    sum = sum+i
print(sum/(length))

#question3
list1 = []
list2 = []
inp = 0
while(inp != 1):
    num = input("Give me the list numbers else typr done for list1: ")
    if(num == "done"):
        inp = 1
    else:
        list1.append(num)

inp2 = 0
while(inp2 != 1):
    num2 = input("Give me the list numbers else typr done for list2: ")
    if(num2 == "done"):
        inp2 = 1
    else:
        list1.append(num2)

list1.sort()
print(list1)



#question 4
tup = (1,23,45,23,12,33,21)
tup_even_list=[]
tup_odd_list=[]
for i in tup:
    if(i%2==0):
        tup_even_list.append(i)
    else:
        tup_odd_list.append(i)

tup_even = tuple(tup_even_list)
tup_odd = tuple(tup_odd_list)

print("odd: ", tup_odd)
print("even: ", tup_even)

#question 5
dic = {
    "keys":"values",
    "aamya":100,
    "dhuv":100,
    "ann":-10,
    "momo":80
}
abc = input("What do you want to choose? \n A - Add a student \n B - Update Marks \n C - Search for a student \n D - Display all students and marks ")

if abc == "A":
    namein = input("add the name: ")
    marksin = input("add the marks: ")
    dic.update({namein:marksin})
elif abc == "B":
    name = input(" What is the name? ")
    marks_new = input(" What are the new marks?  ")
    for key,value in dic.items():
        if(key == name):
            dic.update({name:marks_new})
elif abc == "C":
    name_c = input(" What is the name? ")
    for key,value in dic.items():
        if(key == name_c):
            print(name_c, value)
elif abc == "D":
    for key,value in dic.items():
        print(key, value)

#question 6
words =["apple","banana","kiwi","cherry","mango"]
dict ={}
for i in words:
    l = len(i)
    dict.update({i:l})
print(dict)

#question 8 
list1 =[1,2,3,4]
list2 =[5,6,7,8]
list3 =[1,2,3] 
list4 =[3,4]
s1=set()
s2=set()
s3=set()
s4=set()
for i in list1:
    s1.add(i)
for i in list2:
    s2.add(i)
for i in list3:
    s3.add(i)
for i in list4:
    s4.add(i)

print(s1.intersection(s2))
print(s3.intersection(s4))

#question 9 
list1 =[1,2,3,4,4,5,6,1]
seen = set()
duplicates = set()

for i in list1:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
print(duplicates)

#question 10
abc = input("Hello! give me a string")

s = set()
for i in abc:
    s.add(i)
num = len(s)
print(s)
print(num)