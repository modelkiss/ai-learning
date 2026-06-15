for i in range(1,10):
    print(i)

for i in range(10):
    print(i)

for i in range(1,10,3):
    print(i)

total = 0
for i in range(1,101):
    total += i

print(total)

scores = [80,60,45,95,88,77,92,55,34]
passed_count = 0
for score in scores:
    if score >= 60:
        passed_count += 1
print(f"及格人数：{passed_count}")
print(f"不及格人数：{len(scores) - passed_count}")

password = ""

while password != "123456":
    password = input("请输入密码：")
    if password == "123456":
        print("密码正确")

numbers = [1,2,23,14,35,6,7,18,9,10]

for number in numbers:
    if number > 15:
        print("找到目标")
        print(number)
        break
    else:
        print(number)

for number in numbers:
    if number > 15:
        print("去除目标")
        continue
    else:
        print(number)

values = [1.2,2.3,-3.4,-5.6,0.9,7.7,6.65]

largest = values[0]
for value in values[1:]:
    if value > largest:
        largest = value
        
print(largest)