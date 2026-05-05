import threading
import time
import random

class GILExample:
    def __init__(self):
        self.lock = threading.Lock()
        self.shared_variable = 0

    def increment(self):
        with self.lock:
            for _ in range(1000000):
                self.shared_variable += 1

    def decrement(self):
        with self.lock:
            for _ in range(1000000):
                self.shared_variable -= 1

def thread_func(gil_example, func):
    start_time = time.time()
    func()
    end_time = time.time()
    print(f"Thread finished in {end_time - start_time} seconds")

def main():
    gil_example = GILExample()

    thread1 = threading.Thread(target=thread_func, args=(gil_example, gil_example.increment))
    thread2 = threading.Thread(target=thread_func, args=(gil_example, gil_example.decrement))

    start_time = time.time()
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()
    end_time = time.time()

    print(f"Main thread finished in {end_time - start_time} seconds")
    print(f"Shared variable: {gil_example.shared_variable}")

    gil_example_no_lock = GILExample()

    def increment_no_lock():
        for _ in range(1000000):
            gil_example_no_lock.shared_variable += 1

    def decrement_no_lock():
        for _ in range(1000000):
            gil_example_no_lock.shared_variable -= 1

    thread1_no_lock = threading.Thread(target=increment_no_lock)
    thread2_no_lock = threading.Thread(target=decrement_no_lock)

    start_time_no_lock = time.time()
    thread1_no_lock.start()
    thread2_no_lock.start()
    thread1_no_lock.join()
    thread2_no_lock.join()
    end_time_no_lock = time.time()

    print(f"Main thread no lock finished in {end_time_no_lock - start_time_no_lock} seconds")
    print(f"Shared variable no lock: {gil_example_no_lock.shared_variable}")

if __name__ == "__main__":
    main()