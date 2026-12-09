x = 1000

guess = 1

while True:
    r = x / guess
    print(f"guess={guess}, {x}/{guess} = {r}")
    if r == guess:
        print(f"the root of {x} is {r}")
        exit()

    guess = (guess + r) / 2

