st ={"key":"value", "이름":"홍길동"} # 딕셔너리
print(st)
print(st["이름"])
st["키"] = "값"
print(st)

list_ = []
list_.append(st) #[{},{},{}]
print(list_)

print(st.keys())
list_ = list(st.keys()) # key 값 가져온다.
print(list_)

print(st.items()) # key, value 쌍을 가져온다.
for k, v in st.items():
    print(k, ":", v)