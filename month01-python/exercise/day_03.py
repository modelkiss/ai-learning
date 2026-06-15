temperature = 32

if temperature >= 30:
    print("天气热")
    print("建议多喝水")

daily_minutes = 130
if daily_minutes >= 120:
    print("学习目标达到")
else:
    print("学习目标未达到")

score = 83
if score >= 90:
    level = "优秀"
elif score >= 80:
    level = "良好"
elif score >= 70:
    level = "一般"   
elif score >= 60:
    level = "及格"
else:
    level = "不及格"

print(f"成绩等级：{level}")

age = 25
if 18 <= age <= 60:
    print("已成年，年龄符合")

sample_count = 0
total_loss = 10.0

if sample_count > 0 and total_loss / sample_count < 1:
    print("平均损失较低")

accurary = float(input("请输入准确率,范围0-1之间："))
loss = float(input("请输入损失："))
training_finish = input("是否完成训练（yes/no）：").strip().lower()

if not 0.0 <= accurary <= 1.0:
    print("准确率范围错误")
elif loss < 0.0:
    print("损失不能是负数")
elif training_finish not in ["yes", "no"]:
    print("训练状态输入错误，只能是yes或no")
elif training_finish == "no":
    print("训练状态：未完成")
elif accurary >= 0.9 and loss <= 0.05:
    print("训练状态：已完成，模型效果好")
elif accurary >= 0.8 and loss <= 0.1:
    print("训练状态：已完成，模型效果良好")
elif accurary >= 0.6 :
    print("训练状态：已完成，模型效果一般")
else:
    print("训练状态：已完成，模型效果差,需要重新设计与训练")
    print(f"准确率：{accurary:.4f}，损失：{loss:.4f}，训练状态：{training_finish}")


#BMI计算器
height = float(input("请输入身高（米）：").strip())
weight = float(input("请输入体重（千克）：").strip())
if height <= 0.0 or weight <= 0.0:
    print("身高或体重输入错误，不能小于等于0")
    exit()

bmi = weight / (height ** 2)

if bmi < 18.5:
    print("您的体重过轻")
elif bmi < 24:
    print("您的体重正常")
elif bmi < 27:
    print("您的体重过重")
else:
    print("您的体重肥胖")
