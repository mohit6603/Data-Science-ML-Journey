import multiprocessing,time

def square_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"square {i*i}")

def cube_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"cube {i*i*i}")

if __name__ == '__main__':
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)

    start = time.time()
    p1.start()
    p2.start()

    p1.join()
    p2.join()
    end = time.time()

    print(end - start)