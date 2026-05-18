## day 3

##计算器
def calculator():
  a = float(input("输入第一个数："))
  b = float(input("输入第二个数："))
  op = input("输入运算符(+,-,*,/)：")
  
  if op == "+":
    print (f"{a}+{b}={a + b}")
  elif op == "-":
    print (f"{a}-{b}={a - b}")
  elif op == "*":
    print (f"{a}*{b}={a * b}")
  elif op == "/":
    if b !=0:
      print (f"{a}/{b}={a / b}")
    else:
      print("除数不能为0")
  else:
    print("输入不合法！")


calculator()

def check_password():
  password =input("创建密码：")

  if len(password)<8:
    return"弱密码"
  hashigh = any(c.isupper() for c in password)
  haslow = any (c.islower() for c in password)
  hasnum = any(c.isdigit() for c in password)
  if hashigh and haslow and hasnum:
    return"强密码"
  else:
    return"中密码"
result = check_password()
print("密码强度：", result)
 

def unique_sort(lst):
    return sorted(list(set(lst)))


nums = input("请输入多个数字，空格分隔：")

new_list = [int(i) for i in nums.split()]

res = unique_sort(new_list)

print("去重排序后：", res)