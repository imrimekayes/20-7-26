# start
num = int(input("number of * "))
i = 1
for i in range(1, num +1):
    j = 1
    for j in range(1, i):
        print('*', end=" ")
    print('*')
for i in range(num-1 , 0,-1):
    j = 0
    for j in range(1, i):
        print('*', end=" ")
    print ('*')



# stop