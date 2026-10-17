# numbers=[[1,2,3],
#          [4,5,6],
#          [7,8,9]]
# for i in  (numbers):
#    for j in  (i):
#         print(j, end=" ")
#    print()

# for i in range(0, 3, 1):
#     for j in range(0, 3, 1):
#         print(numbers[i][j])  
      
squares= ['red', 'yellow', 'green']
for i in squares:
     i='white'
     print(i)

for i,square in enumerate(squares):
     print(square , i)

a=len([sum([1,1,1])])   
print(a)
