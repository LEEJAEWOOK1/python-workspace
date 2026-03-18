#C:\ibm3-workspace\python-workspace
'''
file = open("C:\\ibm3-workspace/python-workspace/test2.txt", "a") #w: 파일이 없으면 새롭게 생성, 기존에 파일이 있으면 기존꺼는 사라지고 새롭게 생성, a: 기존에 파일이 있으면 기존내용에 이어서 작성 (append)
file.write("sssss")
file.close()
'''
'''
file = open("C:\\ibm3-workspace/python-workspace/test2.txt", "r") #r: 읽기모드
str_ = file.read()
file.close()
print(str_)
'''
file = open("C:\\ibm3-workspace/python-workspace/test.jpg", "rb")
image = file.read()
file.close()
# 가져오는 파일이 일반적인 파일이 아니면 byte형식으로 써야됨
file = open("C:\\ibm3-workspace/python-workspace/복사이미지.jpg", "wb")
file.write(image)
file.close()