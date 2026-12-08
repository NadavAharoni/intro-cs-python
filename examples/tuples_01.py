# types that we saw:
a1 = 12      # integer
a2 = 12.3    # float
a3 = "$12.3" # string

a4 = a2 + a1
a5 = a3 + "!"
str1 = f"## Hello {a4 + 0.7}%%"

# print(a5)
# print(str1)

a7 = [ 100, a4, str1 ]  # list / array
# print(a7)

a8 = [ 12+6, 'a '+"b!" ]
a8.append(80 + 8)
a9 = a8 + [ 90+9, 100+10]
# print(a9)

a10 = [ a8, a9, [] ]
# print(a10)

t1 = ( 10, 11, 10+2 ) # tuple
p = t1[0] + t1[1]
print( p )

# couple, triple, quadruple, quintuple


