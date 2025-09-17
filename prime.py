y=int(input())
for i in range(2,y+1):
    for j in range(2,i+1):
        if(y%i)==0:
            break
        else:
            print(i ,end="")
     