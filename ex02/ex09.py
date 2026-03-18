class TestClass:
    name = "홍길동"
    def __init__(self): # self는 객체가 만들어져야지만 쓸 수 있는 변수
        self.addr = "주소저장"
    @classmethod # 선언해주면 클래스 이름으로 접근 가능
    def test01(cls):
        print("test01", cls.name) #cls: 클래스 변수 지칭
#tc = TestClass()
TestClass.test01()
print(TestClass.name)
#print(TestClass.addr)