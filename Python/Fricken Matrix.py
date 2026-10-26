row_num = int(input("Input number of rows: "))
col_num = int(input("Input number of columns: "))
multi_list = [[0 for col in range(col_num)] for row in range(row_num)]

for i in range(row_num)
:
    for j in range(col_num):
        print("a{",i,"][",j,"]:",end="")
        x = int(input())
        multi_list[i][j]=x

print("\nThe Given Matrix")
for i in range(row_num):
    for j in range(col-num):
        print(multi_list[i][j],end="")
    print("")

print("\n Diagonal Elements")("\n Diagonal Elements")
for row in range(row_num):
    for col in range(col_num):
        if(row==col or row+col==row_num-1):
            print(multi_list[row][col],end=" ")
        else:
            print(end=" ")
    print("")

print("\nUpper half Elements")
for row in range(row_num):
    for col in range(col_num):
        if(row<=col):
            print(multi_list[row][col],end=" ")
        else:
            print(end=" ")
    print("")

print("\nSum of Column Elements:")
for i in range(row_num):
    for j in range(col_num):
        print(multi_list[i][j],end="\t")
    print("")
cols=[0 for col in range(col_num)]

for i in range(col_num):
    for j in range(row_num):
        cols[i]+=multi_list[j][i]

print("-------------------------")
for i in range(col_num):
    print(cols[i],end="\t")
print()
print("-------------------------")
