# ========== 实验 1：数字，看起来跟 C 一样 ==========
a = 10              # 创建一个整数对象 10，把名字 a 指向它（不是开辟一个叫 a 的盒子）
b = a               # 把名字 b 也指向 a 现在指向的那个对象，没有复制任何东西
print(a, b)         # print 是输出函数，逗号会依次打印多个值并用空格分隔

a = 20              # 字面量 20 是一个新对象，把名字 a 改指向它；b 还指着原来的 10
print(a, b)         # 好好想想这行会打印什么，先别运行

# ========== 实验 2：列表，区别在这里暴露 ==========
list_a = [1, 2]         # 方括号创建一个列表对象，list_a 指向它
list_b = list_a         # 不复制！两个名字指向同一个列表对象（相当于 C 里的两个指针指向同一块内存）
list_b.append(3)        # append 是列表的“末尾追加”方法，它会修改列表本身——这是关键
print("list_a =", list_a)   # 通过 list_b 改的，list_a 会不会变？
print("list_b =", list_b)   # 打印 list_b 自己

# ========== 实验 3：想看是不是同一个对象，用 id() ==========
print(id(list_a))       # id 函数返回对象在内存中的标识号（类似 C 里打印指针地址）
print(id(list_b))       # 如果两行数字完全一样，说明它们真的是同一个对象


def add_item(item, bag=[]):   # 危险：bag=[] 这个空列表只在“定义函数那一刻”创建一次
    bag.append(item)          # 每次调用都往同一个列表里追加
    return bag

print(add_item("apple"))      # 第一次
print(add_item("pear"))       # 第二次


# ========== 差异 1 的收尾：正确的默认参数写法 ==========
def add_item_safe(item, bag=None):        # 默认值用 None，表示“没传这个参数”
    if bag is None:                       # is None 判断是否真的没传；传了空列表也走 else 分支
        bag = []                          # 本次调用专属的新列表，用完就回收
    bag.append(item)                      # 追加元素
    return bag                            # 返回列表

print(add_item_safe("apple"))             # 应该输出 ['apple']
print(add_item_safe("pear"))              # 应该输出 ['pear']，不再是两个
print(add_item_safe("banana"))            # 应该输出 ['banana']
