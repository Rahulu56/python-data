# Function
# Define function
def message(name, mobile, city, id=1):  # name, mobile, id ,city --> Parameters
    return f'Welcome to our site {name}:{id}:{city[0:3]}:{mobile[-4:]}'

m = message("John", "012334556", "mumbai", 123) # call function
print(m)

# Arguments --> Positonal (value) and Key arguments (key=value)
m1 = message("John", "012334556", city="mumbai", id=123) # call function
print(m1)



## Adavance level
# *args (Arbitrary Positional Arguments)
# **kwargs (Arbitrary Key Arguments)

print("Python") # one value  --> one positional arguments
print("Python","java", "html") # multiple -> multiple positional arguments

def add_nums(*numbers, **words): # Telling function that you will get one or more than one values
    return f'numbers are {numbers} and words are {words}'

print(add_nums(23, apple=3000)) # calling function with one value and one value with key
itm_tuple = add_nums(23, "apple", mango=400, orange=1000)# calling function with more values and more values with keys
# for itm in itm_tuple:
#     print(itm)
print(itm_tuple)



## create a function name personal_info, 
# customers_names as arbitrary positional arguments ---> first parameter
## custmomer_datas as arbitrary key arguments ---> second parameter
## call function pass multiple names  and customer data city=, email, mobile
## Inside the function print all customer name one by one line and then print customer data


def personal_info(*customers_names, **custmomer_datas):
    for name in customers_names: 
        print(f"Customer name: {name}")
    print(custmomer_datas)
    
personal_info("John", "Mike","Luke", city="paris", email="123@12", mobile=1233556666)

####### Variable Scope=====
# 1. Local Variable : the variable which is defined inside the function
# 2. Gloabal variable: the variable which is defined outside the function

x = 1000 # Global variable
def func():
    x = 20 # Local variable
    print(f"The x value is {x} inside the function") # 20, local variable overrides gloal variable
    
func()

print("The value of x (global variable) outside function", x) # gloabal variable

x = 1000 # Global variable
def func():
    y = 20 # Local variable
    print(f"The x value is {x} inside the function")
    
func()

print("The value of x (global variable) outside function", x)

###
l = [1,2,3] # global variable
def list_fun(): # define function
    new_list = []  # local variable
    new_list.extend(l) # extend new_list by l
    new_list.append(100) # append/add new value in new_list
    print(f'new list is {new_list} and original list is  {l}')
    
list_fun() # call function
print(f"The global list is {l}")
#print(f"The global list is {l} and loacl list {new_list}")