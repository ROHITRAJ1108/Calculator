# reverse the string
string = str(input("Enter a string: "))
ok = ""
for char in string:
    ok = char + ok   # add the current character in front of ok

print("Reversed string:", ok)
