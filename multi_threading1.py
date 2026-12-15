import threading
import time

def add(a, b):
    time.sleep(1)  # Simulate some work
    print(a + b)

def sub(a, b):
    time.sleep(1)  # Simulate some work
    print(a - b)

# Create threads
thread1 = threading.Thread(target=add, args=(10, 5))
thread2 = threading.Thread(target=sub, args=(10, 5))

# Start threads
thread1.start()
thread2.start()

# Wait for threads to complete
thread1.join()
thread2.join()