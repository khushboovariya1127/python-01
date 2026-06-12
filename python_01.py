print("welcome to the Interactive Personal Data Collector!")
print()
name = str(input("please enter your name: "))
age = int(input("please enter your age: "))
height = float(input("please enter your height in meters: "))
number = int(input("please enter your favourite number: "))
print()
print("thank you! here is  the information we collected:")
print()
print("name:{name},type:{name},memory address: {id(name)}")
print("age:{age},type:{age},memory address: {id(age)}")
print("height:{height},type:{hright},memory address:{id(height)}")
print("favourite number: ,{fav_number},type{fav_number},memory address {id(fav_number)}")
print()
# calculate approximate birt year
current_year = 2026
birth_year = current_year - age
print()
print("your birth year is approximately: {birth_year} based on your age of {age}")
print()
# exit message
print("thank you for using the personal data collector. goodbye!")

