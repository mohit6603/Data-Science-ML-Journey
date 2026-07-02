import multiprocessing, math, sys, time

#increase maximum number of digits for integer conversion

sys.set_int_max_str_digits(100000)

#function to compute factorial of given number
def computer_factorial(number):
    print(f"computing factorial of {number}")
    result = math.factorial(number)
    print(f"factorial of {number} is {result}")
    return result

if __name__ == "__main__":
    numbers = [1000,4000,7000]

    start_time = time.time()
    
    # create a pool of worker rocess
    with multiprocessing.Pool() as pool:
        results = pool.map(computer_factorial,numbers)

    end_time = time.time()

    print(f"results : {results}")
    print(f"time taken : {end_time - start_time} seconds")