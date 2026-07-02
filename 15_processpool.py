# process pool executor

from concurrent.futures import ProcessPoolExecutor
import time

def square_number(number):
    time.sleep(1)
    return f"square : {number*number}"

numbers = [1,2,3,4,5,8,6,0,8]

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as executor:
        results = executor.map(square_number, numbers)

    for r in results:
        print(r)

'''
Allowed ✅ - if __name__ == "__main__":
Main Process
├── Worker Process 1
└── Worker Process 2

Not allowed ❌ (without proper control)
Main Process
├── Worker Process 1
│   ├── Worker A
│   └── Worker B
│
└── Worker Process 2
    ├── Worker C
    └── Worker D


    if __name__ == "__main__" 
    ensures that only the main process creates the process pool. 
    Worker processes execute assigned tasks but do not create additional subprocesses, 
    preventing recursive process creation, runtime errors, and unnecessary resource consumption.
'''