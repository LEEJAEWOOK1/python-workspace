class AAA:
    def aaa(self):
        print("aaa 기능")
class BBB(AAA):
    def bbb(self):
        print("bbb 기능")
    def aaa(self):
        print("bbb의 aaa 기능")
b = BBB()
b.aaa()
b.bbb()

class CCC:
    name : str # 타입 힌트
    def __init__(self): # __init__: 객체가 생성될 때 자동으로 실행되는 초기화 메서드(생성자 역할)
        self.test = "test 값"
        self.name = "이름이 들어값"
    def ccc(self, num : int) -> int:
        print(num)
        return 100;
c = CCC()
c.ccc(100)
print(c.test)
print(c.name)
