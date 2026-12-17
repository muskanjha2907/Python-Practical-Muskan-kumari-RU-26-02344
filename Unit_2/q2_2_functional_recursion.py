# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 2 | Question: 2.2

total_operations = 0  # Global scope counter

def track_op():
    global total_operations
    total_operations += 1

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def fact(n):
    return 1 if n <= 1 else n * fact(n - 1)

def rec_sum(lst):
    return 0 if not lst else lst[0] + rec_sum(lst[1:])

def binary_search(arr, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target: return mid
    elif arr[mid] > target: return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)

def format_result(label, value, prefix="Result"):  # Default & keyword args demo
    local_msg = f"[{prefix}] {label}: {value}"     # Local scope variable
    print(local_msg)

while True:
    print("\n1. Recursive Toolkit  2. Data Pipeline (Lambda/Map/Filter)  3. Exit")
    choice = input("Choose option: ")

    if choice == '1':
        track_op()
        n = int(input("Enter a small positive integer (e.g. 5): "))
        format_result("Fibonacci Sequence", [fib(i) for i in range(n)], prefix="REC")
        format_result("Factorial", fact(n), prefix="REC")
        nums = sorted([int(x) for x in input("Enter numbers separated by space: ").split()])
        format_result("Recursive Sum", rec_sum(nums))
        target = int(input("Enter number to binary search: "))
        format_result("Binary Search Index", binary_search(nums, target, 0, len(nums) - 1))

    elif choice == '2':
        track_op()
        raw = [int(x) for x in input("Enter integers (include negatives): ").split()]
        positives = list(filter(lambda x: x >= 0, raw))
        evens = list(filter(lambda x: x % 2 == 0, positives))
        squared = list(map(lambda x: x ** 2, evens))
        format_result("Cleaned Positives", positives, prefix="PIPE")
        format_result("Extracted Evens", evens, prefix="PIPE")
        format_result("Squared Values", squared, prefix="PIPE")

    elif choice == '3':
        print(f"Exiting. Total operations executed: {total_operations}")
        break
    else:
        print("Invalid choice.")