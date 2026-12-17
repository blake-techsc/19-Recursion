"""
Recursion is when a function calls itself
It's a way to break down problems into smaller repeatable steps
Similar to a loop made with funciton calls

Iteration vs recursion:
Iteration is using a loop, recursion uses function calls
"""

class DomainError(Exception):
    """Custom exeption"""
    pass

# Iteration:

def walk(steps):
    for step in range(1, steps+1):
        print(f"You take step {step}")

walk(100)

def walk_recursively(steps):
    """Recursive example"""
    # you MUST have a return condition (base condition) before calling the function again
    # if you dont then you'll get a recursion error (pretty much a *stack overflow*)
    print(f"Function called with {steps} steps")
    if steps == 0:
        return
    walk_recursively(steps -1)
    print(f"You take recursive step {steps}")

def walk_recursively_try(steps):
    """Recursive example"""
    if steps == 0:
        return
    try:
        walk_recursively(steps-1)
        print(f"You take step {steps}")
    except RecursionError:
        print("Recursion error met")

walk_recursively(3)

def factorial(x):
    """
    The factorial of a number is the product of all positive integers up to that number
    eg. 5! = 5 x 4 x 3 x 2 x 1
    """

    # iterative example
    # result = 1
    # if x > 0:
    #     for y in range(1, x+1):
    #         result *=y
    # return result

    # recursive example:
    if x < 0:
        raise DomainError("That value does NOT belong here!!!")
    if x <= x <= 1:
        return 1
    else:
        return x * factorial(x-1)

print(factorial(-5))

"""
Pros and cons:
Iteration:
- Pros: faster, less memory
- Cons: code can be longer
Recursion:
- Pros: shorter, elegeant, easier to read
- Cons: slower, can cause recursion depth errors
"""