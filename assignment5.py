# Question 1
f = open ("names.txt", "w+")
i = 1
while(i==1):
    name = input("Enter your name or press 0 to exit: ")
    if(name == "0"):
        i = 0
    else:
        f.write(name+"\n")
f.seek(0)
content = f.read()
print(content)
f.close()


# Question 2
f = open("log.txt","a+")
f.write("Program ran successfully!\n")
f.seek(0)
line = f.read()
print(line)
f.close()


# Question 3
nums = [5,10,15,20,25]
print(nums)
new_nums = [x for x in nums if x>15]
print(new_nums)


# Question 4
import json
cities = {
    "Delhi": 19000000,
    "Mumbai": 20000000,
    "Chennai": 11000000
}
more_name = input("Name of the city? ")
more_pop = int(input("Population is how much?"))
cities[more_name] = more_pop
# Save to JSON file
with open("data.json", "w") as f:
    json.dump(cities, f, indent=4)
# Load JSON and print data
with open("data.json", "r") as f:
    data = json.load(f)
print("City populations:")
for city, population in data.items():
    print(city, ":", population)


#Question 5
try:
    f = open("data.txt","r")
except:
    print("File not found")


