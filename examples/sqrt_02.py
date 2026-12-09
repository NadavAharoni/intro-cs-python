def square_root(x):
    guess = 1
    while True:
        r = x / guess
        # print(f"guess={guess}, {x}/{guess} = {r}")
        if r == guess:
            return guess
        guess = (guess + r) / 2


number = 1000
root = square_root(number)
print(f"**** the root of {number} is {root} ****")
