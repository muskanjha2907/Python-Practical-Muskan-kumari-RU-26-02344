# Name: MUSKAN KUMARI | Roll No: RU-26-02344 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate():
    print("\nOperations: +, -, *, /, pow, sqrt, log, sin, cos")
    op = input("Enter operation (or 'exit'): ").strip().lower()
    if op == 'exit':
        return False

    status = "FAILED"
    try:
        if op in ['+', '-', '*', '/', 'pow']:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if op == '+': res = a + b
            elif op == '-': res = a - b
            elif op == '*': res = a * b
            elif op == '/': res = a / b
            elif op == 'pow': res = math.pow(a, b)
            expr = f"{a} {op} {b}"
        elif op in ['sqrt', 'log', 'sin', 'cos']:
            a = float(input("Enter number: "))
            if op == 'sqrt':
                if a < 0:
                    raise NegativeSqrtError("Cannot take square root of a negative number.")
                res = math.sqrt(a)
            elif op == 'log': res = math.log(a)
            elif op == 'sin': res = math.sin(math.radians(a))
            elif op == 'cos': res = math.cos(math.radians(a))
            expr = f"{op}({a})"
        else:
            raise ValueError("Unsupported operation.")

    except NegativeSqrtError as e:
        print("Custom Error:", e)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large (Overflow).")
    except ValueError as e:
        print("Value Error:", e)
    else:
        print(f"Result: {res:.4f}")
        history.append({"expression": expr, "result": round(res, 4)})
        status = "SUCCESS"
    finally:
        print(f"[Audit] Operation Status: {status} | Valid History Count: {len(history)}")
    return True

while calculate():
    pass

print("\nCalculation History:", history)