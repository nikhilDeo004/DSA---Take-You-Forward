def rat(m):
    for i in range(m+1):
        for j in range(i):
            print(j+1,end=" ")
        print(" ")


rat(5)