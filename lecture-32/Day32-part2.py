import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number:", i)
        time.sleep(1) # Pause for 1 second
        print("Done")
        
        
def print_numbers_by_range(num, sentence):
    print(num, type(num))
    for i in range(num):
        print(f"{sentence}--> Number:", i)
        time.sleep(1) # Pause for 1 second
        print("Done")
        
# Create a thread that runs the print_numbers function
thread1 = threading.Thread(target=print_numbers)
thread2 = threading.Thread(target=print_numbers)

thread3 = threading.Thread(target=print_numbers_by_range, args=(5,"thread3"))
thread4 = threading.Thread(target=print_numbers_by_range, args=(10, "thread4"))

# Start both threads
# thread1.start()
# thread2.start()
thread3.start()
thread4.start()

# Wait for both threads to finish
# thread1.join()
# thread2.join()
thread3.join()
thread4.join()

print("Done with multithreading")

# print("Calling function first time")
# print_numbers()

# print("Calling function second time")
# print_numbers()