# import multiprocessing  # ---> multiprocessing.Process()
from multiprocessing import Process
import time

def square(numbers):
    result = [ n * n for n in numbers]
    print(f'Squares: {result}')


if __name__ == '__main__':
    num1 = range(100)
    num2 = range(100, 200)


    p1 =  Process(target=square, args=(num1,))
    p2 =  Process(target=square, args=(num2,))

    start = time.time()
    # Start excuting, p1 and p2 both are running parrelleling
    p1.start()
    p2.start()

    ## Wait to finish them
    p1.join()
    p2.join()
    
    
    print(f"Time taken: {time.time() - start:.2f} sec")


