# 27-2-26    DAY-35


#                                                                TASKS

# TASK-1:
'''Enter Number:5
1 2 3 4 5 
2 4 6 8 10 
3 6 9 12 15 
4 8 12 16 20 
5 10 15 20 25'''

'''n=int(input("Enter Number:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i*j,end=" ")
    print()'''

# TASK-2:
'''Enter Range:3
1 2 3 
1 2 3 '''

'''n=int(input("Enter Range:"))
for i in range(1,n):
    for j in range(1,n+1):
        print(j,end=" ")
    print()'''


# TASK-3:
'''Enter Range:3
1 1 1 
2 2 2 
3 3 3'''

'''n=int(input("Enter Range:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()'''

# TASK-4:
'''1 2 3
   4 5 6
   7 8 9'''

'''n=1
for i in range(3):
    for j in range(3):
        print(n,end=" ")
        n+=1
    print()'''

# TASK-5:
'''1
   2 3
   4 5 6
   7 8 9 10'''

'''n=1
for i in range(4):
    for j in range(i+1):
        print(n,end=" ")
        n+=1
    print()'''

n=int(input("Enter Range:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
        i+=1
    print()

# TASK-6:
'''1
   1 2
   1 2 3
   1 2 3 4'''

'''n=int(input("Enter Range:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''
