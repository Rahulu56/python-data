# sys module ---> Access system specific parameters and functions for handling arguments, system path and exit

import sys

print("System arguments", sys.argv)

print("Script name", sys.argv[0])

# User giving name and data as string

print(f'User name is {sys.argv[1]}')

for i in sys.argv[2]: # 1234
    print(f"Item is {i}")
    
    
## Access the file of another folder    
# import folder1.p1

# square_num = folder1.p1.fun(2)
# print(square_num)


# import sys
sys.path.append("folder1") # Adding the folder to the Python' search path

import p1
import p2

square_num = p1.fun(2)
print(square_num)

print(p2.add())