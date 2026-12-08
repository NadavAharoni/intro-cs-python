file = open("kinneret.csv", encoding="utf-8")
text = file.read()
file.close()

print(len(text), type(text))
print()
print(text[0:100])

# lines = text.splitlines()
# print(len(lines))
# print(lines[0])
# print(lines[1])
