language = "english"
if language == "english":
    print("Hello")
print("End")

language = "russian"
if language == "english":
    print("Hello")
else:
    print("Привет")
print("End")

language = "german"
if language == "english":
    print("Hello")
elif language == "german":
    print("Hallo")
elif language == "french":
    print("Salut")
else:
    print("Привет")

language = "russian"
daytime = "morning"
if language == "english":
    if daytime == "morning":
        print("Good morning")
    else:
        print("Good evening")
else:
    if daytime == "morning":
        print("Доброе утро")
    else:
        print("Добрый вечер")

months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
n = int(input("Номер месяца: "))
if 1 <= n <= 12:
    print(months[n-1])
else:
    print("Номер должен быть от 1 до 12")

n = int(input("Число: "))
if n % 2 == 0:
    print("Чётное")
else:
    print("Нечётное")

n = int(input("N: "))
if n > 40:
    print("stonks")
elif n < 40:
    print("not stonks")
else:
    print("N равно 40")

def is_year_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

year = int(input("Год: "))
print(is_year_leap(year))

def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d*d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

n = int(input("Число: "))
print(is_prime(n))

a = float(input("a: "))
b = float(input("b: "))
lower = -(abs(-138/2)**1.3)
upper = abs((-69 / 28**5.1)*4)
if a > 3.6*b or lower <= b <= upper:
    a, b = b, a
print("a =", a, "b =", b)

numbers = []
for i in range(5):
    numbers.append(int(input("Число: ")))
print("Все уникальны:", len(set(numbers)) == 5)
even = negative = in_range = 0
for n in numbers:
    if n % 2 == 0:
        even += 1
    if n < 0:
        negative += 1
    if -256 <= n <= 1024:
        in_range += 1
print("Чётных:", even, "Отрицательных:", negative, "В диапазоне:", in_range)

a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if c == -3:
    print("Знаменатель равен нулю")
else:
    x = (a**2 + b**3)/(c+3)
    print("x =", x)
    if x.is_integer():
        print("Чётное" if int(x) % 2 == 0 else "Нечётное")
    else:
        print("Результат не целый")
