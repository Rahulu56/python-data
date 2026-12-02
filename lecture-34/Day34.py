""" Python Async/Await   
=====================================
async/await is a to write concurrent code in Python that looks clean and readable epsecially for I/O bound tasks like.

# Downlading files, Web requests, Reading/writing files, Waiting for user input.

Instead of waiting blocking the whole program, async lets your program do other things while waiting.

## Example: You say: "Notify me when my coffee is ready", Then you go back to coding instead of standing and waiting.

That's asynchronous programming --> you don't block your time on one task.
"""

### Basic  async/await

import asyncio

# async def download_file(filename, delay):  # Asynchronous function ---> create a coroutine
#     print(f"Downloading {filename}...") # print
#     await asyncio.sleep(delay) # wait  ---> simulates waiting 2 second (like downloading)
#     print(f"Downloaded {filename}!") # print
    
    
# # await keyword always use inside of an async function. For calling an async function, I will call with await keyword inside other function

# # Main function
# async def main():
#     # Run dowloads one after another (not efficient)
#     await download_file("file1.txt", 2)
#     await download_file("file2.txt", 2)
#     await download_file("file3.txt", 2)
    
# ## Run the async program
# asyncio.run(main())


### Run tasks concurrently with asyncio.gather()

import asyncio

async def download_file(filename, delay):  # Asynchronous function ---> create a coroutine
    print(f"Downloading {filename}...") # print
    await asyncio.sleep(delay) # wait  ---> simulates waiting 2 second (like downloading)
    print(f"Finished {filename}!") # print
    
    
# await keyword always use inside of an async function. For calling an async function, I will call with await keyword inside other function

# Main function
async def main():
    # Run all tasks concurrently
    # All start together, and finsih after 2 seconds
    # This is true async concurrency. This is how real aync apps work to handle many I/O tasks at once
    await asyncio.gather( download_file("file1.txt", 2), download_file("file2.txt", 2), download_file("file3.txt", 2) )
    
## Run the async program
asyncio.run(main())
