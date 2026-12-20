# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b


def div(a, b):
    return a / b  # may raise ZeroDivisionError


def power(a, b):
    return math.pow(a, b)  # may raise OverflowError / ValueError


def sqrt(a, _=None):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(a)


def log(a, base=math.e):
    return math.log(a, base)  # ValueError for a <= 0


def trig(func, degrees):
    rad = math.radians(degrees)
    return {"sin": math.sin, "cos": math.cos, "tan": math.tan}[func](rad)


def get_number(prompt):
    return float(input(prompt))  # ValueError on bad input


def calculate(choice):
    if choice in ("1", "2", "3", "4", "5"):
        a, b = get_number("First number : "), get_number("Second number: ")
        ops = {"1": ("+", add), "2": ("-", sub), "3": ("*", mul), "4": ("/", div), "5": ("^", power)}
        sym, fn = ops[choice]
        return f"{a} {sym} {b}", fn(a, b)
    if choice == "6":
        a = get_number("Number: ")
        return f"sqrt({a})", sqrt(a)
    if choice == "7":
        a = get_number("Number: ")
        base = input("Base (blank for natural log): ").strip()
        return (f"log({a}, base {base})", log(a, float(base))) if base else (f"ln({a})", log(a))
    if choice in ("8", "9", "10"):
        name = {"8": "sin", "9": "cos", "10": "tan"}[choice]
        a = get_number("Angle in degrees: ")
        return f"{name}({a} deg)", trig(name, a)
    raise KeyError(choice)


def main():
    menu = ("\n1.Add 2.Sub 3.Mul 4.Div 5.Power 6.Sqrt 7.Log 8.Sin 9.Cos 10.Tan "
            "11.History 0.Exit")
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "11":
            print("--- History ---")
            for i, (expr, res) in enumerate(history, 1):
                print(f"{i}. {expr} = {res}")
            if not history:
                print("(empty)")
            continue
        ok = False
        try:
            expr, result = calculate(choice)
        except ValueError as e:
            print("  ValueError: invalid input or math domain error ->", e)
        except ZeroDivisionError:
            print("  ZeroDivisionError: division by zero is not allowed")
        except OverflowError:
            print("  OverflowError: result too large")
        except NegativeSqrtError as e:
            print("  NegativeSqrtError:", e)
        except KeyError:
            print("  Invalid menu choice")
        else:
            print(f"  Result: {expr} = {result}")
            history.append((expr, result))
            ok = True
        finally:
            print(f"  [Audit] success={ok} | valid calculations stored: {len(history)}")


if __name__ == "__main__":
    main()
