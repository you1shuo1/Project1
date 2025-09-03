# 复习一下今天的python异常

try:
    score = int(input("Please input your score:"))
    if score < 0:
        raise Exception("Your score is wrong! Score must be bigger than zero")
except Exception as e:
    print(e)
else:
    print(f"Your score is {score}")
finally:
    print("Program is over!")