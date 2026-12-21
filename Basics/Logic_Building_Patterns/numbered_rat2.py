def rat(m):
    for i in range(1, m + 1):
        for j in range(i):
            print(i, end=" ")
        print()


rat(5)