# ========== 正常缩进的三种结构，一次看全 ==========
score = 85  # 定义一个整数

if score >= 90:  # 冒号表示“这里开始一个块”
    print("优秀")  # 缩进 4 空格，属于 if 的块内
elif score >= 60:  # elif 必须和上面的 if 完全对齐，一列都不能差
    print("及格")
else:  # else 同理
    print("不及格")

for i in range(3):  # range(3) 生成 0、1、2 三个数（不含 3）
    print("第", i, "次")  # 循环体，比 for 多缩进一层
print("循环结束")  # 不缩进，说明它在循环外面，只执行一次


def greet(name):  # 函数体也是靠缩进界定的
    if name == "":  # 嵌套块：每深一层，再多缩进 4 空格
        return "名字不能为空"
    return "你好，" + name  # 和上面 if 同层，所以它不属于 if 块，一定会执行


print(greet("xixi"))  # 输出：你好，xixi

if score > 100:
    pass  # pass 是空占位符；Python 不允许出现空块，没内容就写 pass



# ========== 差异 3：函数里改参数，什么时候能改到外面 ==========

# 情况 A：不可变对象 —— 函数内“改”不到外面
def change_num(n):          # n 拿到的是整数 1 这个对象
    n = 100                 # 这是给名字 n 重新贴标签，指向新对象 100
    print("函数内 n =", n)  # 函数内是 100

num = 1
change_num(num)             # 把 1 传进去
print("函数外 num =", num)  # 应该还是 1

# 情况 B：可变对象 —— 原地修改能改到外面
def change_list(lst):       # lst 拿到的是那个列表对象
    lst.append(99)          # append 直接修改对象本身，没有重新赋值

nums = [1, 2]
change_list(nums)           # 传进去
print("函数外 nums =", nums)  # 变成了 [1, 2, 99]

# 情况 C：可变对象，但函数里重新赋值 —— 又改不到外面了
def rebind_list(lst):       # lst 拿到列表对象
    lst = [9, 9]            # 重新贴标签，指向一个新列表；外面那个还是老样子
    lst.append(88)          # 改的是这个新列表

nums2 = [1, 2]
rebind_list(nums2)
print("函数外 nums2 =", nums2)  # 还是 [1, 2]



# ========== 差异 4：引用计数 ==========
import sys                    # sys 模块里有 getrefcount 函数

a = [1, 2, 3]                 # 创建一个列表，只有名字 a 指向它
print(sys.getrefcount(a))     # getrefcount 返回引用计数；注意它自己也会让计数 +1

b = a                         # 再贴一个名字
print(sys.getrefcount(a))     # 计数涨了

del b                         # del 删的是“名字 b”，不是删除列表本身
print(sys.getrefcount(a))     # 计数掉回去了，列表还活着，因为 a 还指着

a = None                      # 最后一个名字也改指向别处 → 列表引用数归零 → 自动回收




# ========== 差异 5：四种遍历，覆盖你以后 95% 的场景 ==========
fruits = ["apple", "pear", "banana"]

for f in fruits:                    # 直接拿元素，不需要索引，也不需要知道长度
    print(f)

for i, f in enumerate(fruits):      # enumerate 同时给“下标 + 元素”，需要序号时用它
    print(i, f)

for a, b in zip([1, 2, 3], [10, 20, 30]):   # zip 把两个列表并排拉链式配对
    print(a, b)

scores = {"math": 90, "english": 85}
for k, v in scores.items():         # 字典遍历用 .items() 同时拿键和值
    print(k, v)

names = [x.upper() for x in fruits] # 列表推导式：一行把一个列表变成新列表
print(names)                        # upper 是字符串方法，转大写
