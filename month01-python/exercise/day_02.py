x= 3
print(x)
x = 5
print(x)

a = 3
b = a
a = 5
print(a)
print(b)

age = 26
laearning_rate = 0.05
name = "张三"
is_training = True

print(type(age))
print(type(laearning_rate))
print(type(name))
print(type(is_training))

a = 3
b = 7

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

accurary = 0.05
print(accurary >= 0.06)
print(accurary <= 0.06)
print(accurary != 0.06)

loss = 0.30
is_good_model  = accurary >= 0.06 and loss <= 0.05
print(is_good_model)

has_gpu = True
enough_memory = False

print(has_gpu and enough_memory)
print(has_gpu or enough_memory)
print(not has_gpu)

dataset = "mnist"
model = "cnn2"

experiment_name = dataset + "_" + model
print(experiment_name)
print(f"模型：{model}, 数据集：{dataset}，实验名称：{experiment_name}，准确率：{accurary:.4f}")

text = "hello world"
print(text.strip())
print(text.upper())
print(text.lower())
print(text.title())
print(text.replace("world", "python"))

age_text = "26"
print(int(age_text))
print(type(int(age_text)))

rate_text = "0.05"
print(float(rate_text))
print(type(float(rate_text)))

number_text = 100
print(str(number_text))
print(type(str(number_text)))


name = input("请输入姓名：").strip()
age = int(input("请输入年龄：").strip())
daily_minutes = int(input("请输入每天学习的分钟数：").strip())
days = int(input("请输入学习天数：").strip())

total_minutes = daily_minutes * days
total_hours = total_minutes / 60
average_hours = daily_minutes / 60
reaches_target = daily_minutes >= 120

print()
print("===========学习统计===========")
print(f"姓名：{name}, 年龄：{age}, 每天学习分钟数：{daily_minutes}, 学习天数：{days}")
print(f"总学习分钟数：{total_minutes}, 总学习小时数：{total_hours:.2f}, 平均学习小时数：{average_hours:.2f}")
print(f"是否达到目标：{reaches_target}")

#模型训练成本计算器
seconds_each_epoch = int(input("请输入每个epoch的秒数：").strip())
epochs = int(input("请输入训练的epoch数：").strip())
cost_gpu_per_hour = float(input("请输入GPU每小时成本：").strip())
gpu_num = int(input("请输入GPU数量：").strip())

total_seconds = seconds_each_epoch * epochs
total_hours = total_seconds / 3600
total_cost = total_hours * cost_gpu_per_hour * gpu_num
print(f"总训练秒数：{total_seconds}, 总训练小时数：{total_hours:.2f}, 总训练成本：{total_cost:.2f}")

#BMI计算器
height = float(input("请输入身高（米）：").strip())
weight = float(input("请输入体重（千克）：").strip())
bmi = weight / (height ** 2)
print(f"您的BMI值为：{bmi:.2f}")

