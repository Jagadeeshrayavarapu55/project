a=input().lower()
b = ["a", "e", "i", "o", "u"]
if a in b:
    print("vowel")
else:
    print("cont")

name="jagadeesh".lower()
c=0
for i in name:
    if i in b:
        c+=1
