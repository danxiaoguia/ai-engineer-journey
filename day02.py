# 简易到手工资计算器
# 说明：比例是简化示意值，真实计算还要看缴费基数和专项附加扣除

salary = float(input("请输入你的税前工资(元)："))

# 个人缴纳部分：月薪乘以各自的比例，比例是可调的参数，不要写死在算式里
pension = salary * 0.08  # 养老保险
medical = salary * 0.02  # 医疗保险
unemployment = salary * 0.005  # 失业保险

rate = input("公积金比例是 5% 还是 7%？请输入数字：")

if rate == "5":  # 字符串比较要用 ==，而且右边必须加引号，因为 rate 是文本不是数字
    housing = salary * 0.05  # 公积金
elif rate == "7":
    housing = salary * 0.07  # 公积金
else:
    print("输入有误，默认按 5% 计算公积金")
    housing = salary * 0.05  # 公积金

total = pension + medical + unemployment + housing  # 个人缴纳总额
take_home = salary - total  # 到手工资

print(f"你的税前工资是：{salary:.2f} 元")
print(f"养老保险：{pension:.2f} 元")
print(f"医疗保险：{medical:.2f} 元")
print(f"失业保险：{unemployment:.2f} 元")
print(f"公积金：{housing:.2f} 元")
print(f"个人缴纳总额：{total:.2f} 元")
print(f"到手工资：{take_home:.2f} 元")
