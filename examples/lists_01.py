a = []
b = [1, 2, 3]

print(a)
print(b)

for i in range(5):
    a.append(i*10)
    b.append(i)

print(a)
print(f"b={b}")

c = [0,1] * 15
print(f"c={c} length of c = {len(c)}")

d = a + b
print(f"d={d}")

value_c_12 = c[12]

b[0] = 44
b[2] = b[2] + 2000
print(f"b={b}")

a[-1] = 300
print(f"a= {a}")

print("=============")
print(f"d  = {d}")
d2 = d[::2]
print(f"d2 = {d2}")

print("===== range and list ========")

# start from 10, steps of 5
# until 101 - not including 101
r = range(10,101,5)
print(f"r={r}")

a = list(r)
print(f"a={a}")

print("===== copying lists ========")
b = a
c = a[0:10]
d = a[:]

print(f"b={b}")
print(f"c={c}")
print(f"d={d}")

c[1] = 9876
print(f"c={c}")
print(f"a={a}")

b[1] = 5678
print(f"b={b}")
print(f"a={a}")

d[3] = 1234567
print(f"d={d}")
print(f"a={a}")

numbers = [
    1,
    2,
    3
]

print("===== lists of strings ========")

holidays = [
    "ראש השנה",
    "יום כיפור",
    "סוכות",
    "שמיני עצרת",
    "שמחת תורה",
    "חנוכה",
    "ט״ו בשבט",
    "פורים",
    "פסח",
    "ל״ג בעומר",
    "שבועות",
]

print(holidays)

a1 = ["Hello", 7, "World", 12]
print(a1)

print()
print("============ strings =============")
hello = "Hello World"
s = hello[0:3]
print(s)

hello2 = hello + "! Shalom"
print(hello2)

hello3 = f"Hello {100+300}"
print(hello3)

