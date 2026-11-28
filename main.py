# Copyright(c) 2026 userdev265scratchandpython and contributors
# This software is licensed under Gnu GPLv3.
# Original source code at https://gitlab.com/userdev265scratchandpython/goldbach-conjecture-py

# Import argument support, currently not the best.
from sys import argv

# import the maths square root feature and en.
from math import isqrt as sqrt

# check if a number is prime or not.
primes = set()
nonprimes = set()
def _is_prime(num: int = 0):
    if num in primes:
        return True
    if num in nonprimes:
        return False
    if num == 0:
        nonprimes.add(num)
        return False
    if num % 2 == 0:
        if num != 2:
            nonprimes.add(num)
            return False
    for val in range(2, int(round(sqrt(num)+1)), 1):
        if num % val == 0:
            if not val in [1, num]:
                nonprimes.add(num)
                return False
    primes.add(num)
    return True


# check if a value is a number or not.
def IsInteger(num: int = 0):
    try:
        int(num)
    except TypeError:
        return False
    except ValueError:
        return False
    if "." in str(num):
        return False
    return True

# start the verification of arguents.
inp = ""
if True:
    if len(argv) == 1:
        print("No arguments provided.")
    else:
        print("Using first provided value.")
        inp = argv[1]
        if IsInteger(inp):
            print("Provided value is a number. Continuing.")
            valgood = True
        else:
            print("Provided value is NOT a number. Going to input prompt.")
            inp = ""

# start interactive mode if no or bad argumet.
if inp == "":
    print("==== Integer sum above 2 verification ====")
    valgood = False
    found_good = False
    while not valgood:
        inp = input("Number Above 2 > ")
        if IsInteger(inp):
            print("Provided value is a number. Continuing.")
            valgood = True
        else:
            print("Provided value is NOT a number. Returning to input prompt.")

# convert inp to an integer.
inp = int(inp)

# set an index to 0.
idx = 0

# warn if odd or even. This uses a modulo of(python uses % to symbolize it).
if (inp % 2) == 0:
    print("Even number. Chances of a solution are very high if not 100%.")
else:
    print("Odd number. Chances of a solution are lower.")

# warn if a value is too high, configure treshhold here. :)
if inp >= 100000:
    print("Your value is VERY high. It may take a while to find a solution or tell you if there are none.")

# make sure to lower output and slightly improve speeds.
foundvals = []
continuel = True

# big boost by delaying output. :)
vals = ""

# calculate. :)
if inp <= 2:
    print("Your value is too low. Please try an higher non-negative value.")
else:
    print("Calculating... 0%\b\b", end="", flush=True)
    for val in range(0, int(round((inp + 1) / 2))):
        total = int(round((inp + 1) / 2))
        step = max(1, total // 100)
        val2 = inp - val
        if _is_prime(val2):
            if _is_prime(val):
                foundvals.append(val)
                foundvals.append(val2)
                found_good = True
                idx += 1
                vals = f"{vals}\n{idx}) {inp} : {val} + {val2}"
        if (val + 1) % step == 0:
            percent = f"{(val + 1) / total * 100:.0f}%"
            print(percent, end="\b" * len(percent), flush=True)
        if not continuel:
            break
    print("")
    if not found_good:
        print(f"No solutions found. This may be due to an odd number if {inp} - 2 is not prime.")
    else:
        print(vals)
print("Press Enter/Return to exit.")
input()
