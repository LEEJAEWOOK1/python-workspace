tp = 10,20,30 # tuple: 한번 저장된 값은 변경할 수 없다.([]리스트로 변환 후 가능) -> 신뢰할 수 있다
print(type(tp))
print(tp)
print(tp[0])
#tp[0] = 12345
#print(tp)

a,b,c = tp #언패킹: 묶여있는 데이터를 하나씩 꺼내서 변수에 나눠 담는다.
print(a,b,c)