import random
# range(1,5) => (1,5,1) 1씩 증가
for i in range(5): #(0,5,1)
    print(random.random(), end=" ,")
print()
for i in range(5): #(0,5,1)
    print(random.randrange(1,3), end=" ,") # randrange: 정수 랜덤 뽑기

list = [1,2,3,4,5,6,7,8,9]
