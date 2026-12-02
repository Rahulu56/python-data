import threading # from threading import Thread # from multiprocessing import Process
import requests
import Day33  # Day33.square() , 

def download_file(url, filename):
    print(f'downlading {filename}')
    response = requests.get(url) # to get content from url
    with open(filename, 'wb') as file:
        file.write(response.content)
    print(f'Finshed {filename}')
    
    
# URLS
urls = [ ("https://httpbin.org/delay/1", "file1.json"), 
        ("https://httpbin.org/delay/3", "file2.json"), 
        ("https://httpbin.org/delay/6", "file3.json")]


# Create and start threads
threads = []
for url, filename in urls:
    thread = threading.Thread(target=download_file, args=(url, filename))
    threads.append(thread)
    thread.start()
    
    
# wait for all threads to finish
for t in threads:
    t.join()
    
print("All downloads completed!")    