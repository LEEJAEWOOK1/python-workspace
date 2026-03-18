class MyClass:
    def test(self):
        print("myclass 기능")
class TestClass(MyClass): # 상속
    def testClass(self):
        print("testClass 기능")

tc = TestClass()
tc.test()
tc.testClass()

class AAA:
    def aaa(self):
        print("aaa 기능")
class BBB:
    def bbb(self):
        print("bbb 기능")
    def test(self):
        print("bbb test")
class CCC(AAA, BBB): # 다중 상속
    def ccc(self):
        print("ccc 기능")
        super().test() #self.test() #super: 부모 클래스의 메서드롤 호출
    def test(self):
        print("자식 test")
c = CCC()
c.aaa()
c.bbb()
c.ccc()