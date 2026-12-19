# лабораторная работа №6. python и библиотеки
#
# каргин глеб сергеевич, ист-311, 1 курс

import math
import gzip
import struct
import subprocess
import urllib.request
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay

# обзорная часть: цельсии и фаренгейты

celsius = np.array([-40, -10, 0, 8, 15, 22, 38], dtype=float)
fahrenheit = np.array([-40, 14, 32, 46.4, 59, 71.6, 100.4], dtype=float)

print("Цельсий:", celsius)
print("Фаренгейт:", fahrenheit)

plt.figure(figsize=(8, 5))
plt.plot(celsius, fahrenheit, "o-", color="red", label="Данные")
plt.xlabel("Градусы Цельсия")
plt.ylabel("Градусы Фаренгейта")
plt.title("Температура в двух шкалах")
plt.grid(True)
plt.legend()
plt.show()

# формула перевода: F = C * 9 / 5 + 32.

celsius_to_fahrenheit = dict(zip(celsius, fahrenheit))
for c, f in celsius_to_fahrenheit.items():
    calculated = c * 9 / 5 + 32
    print(f"{c:5.1f} °C -> {calculated:6.1f} °F (в таблице {f:6.1f} °F)")

model_c_f = LinearRegression()
model_c_f.fit(celsius.reshape(-1, 1), fahrenheit)
predicted_f = model_c_f.predict(celsius.reshape(-1, 1))

print("Наклон:", round(model_c_f.coef_[0], 4))
print("Свободный член:", round(model_c_f.intercept_, 4))
for c, actual, predicted in zip(celsius, fahrenheit, predicted_f):
    print(f"{c:5.1f} °C | фактически {actual:6.1f} °F | модель {predicted:6.1f} °F")

x_c = np.arange(-70, 121, 10)
y_f = x_c * 9 / 5 + 32

plt.figure(figsize=(8, 5))
plt.plot(x_c, y_f, "b-", label="Расчёт по формуле")
plt.scatter(celsius, fahrenheit, color="red", label="Исходные точки")
plt.xlabel("Градусы Цельсия")
plt.ylabel("Градусы Фаренгейта")
plt.title("Перевод Цельсия в Фаренгейт")
plt.grid(True)
plt.legend()
plt.show()

# задание 1. фаренгейты в кельвины
#
# формула: K = (F − 32) * 5 / 9 + 273.15.

fahrenheit_start = np.arange(-40, 213, 18, dtype=float)
kelvin_start = (fahrenheit_start - 32) * 5 / 9 + 273.15

for f, k in zip(fahrenheit_start, kelvin_start):
    print(f"{f:6.1f} °F -> {k:7.2f} K")

plt.figure(figsize=(8, 5))
plt.plot(fahrenheit_start, kelvin_start, "s-", color="green", label="Расчётные точки")
plt.xlabel("Градусы Фаренгейта")
plt.ylabel("Кельвины")
plt.title("Зависимость Кельвинов от Фаренгейтов")
plt.grid(True)
plt.legend()
plt.show()

model_f_k = LinearRegression()
model_f_k.fit(fahrenheit_start.reshape(-1, 1), kelvin_start)
predicted_k = model_f_k.predict(fahrenheit_start.reshape(-1, 1))

print(f"Формула модели: K = {model_f_k.coef_[0]:.4f} * F + {model_f_k.intercept_:.4f}")
for f, actual, predicted in zip(fahrenheit_start, kelvin_start, predicted_k):
    print(f"{f:6.1f} °F | по формуле {actual:7.2f} K | модель {predicted:7.2f} K")

x_f = np.arange(-70, 121, 10, dtype=float)
y_k = (x_f - 32) * 5 / 9 + 273.15

plt.figure(figsize=(8, 5))
plt.plot(x_f, y_k, "b-", label="Значения по формуле")
plt.scatter(fahrenheit_start, kelvin_start, color="green", label="Исходные точки")
plt.xlabel("Градусы Фаренгейта")
plt.ylabel("Кельвины")
plt.title("Перевод Фаренгейтов в Кельвины")
plt.grid(True)
plt.legend()
plt.show()

# задание 2. репозиторий github

repo_url = "https://github.com/zexymys/Kargin-Gleb-Sergeevich-IST-311.git"
repo_dir = Path("/content/Kargin-Gleb-Sergeevich-IST-311")

if repo_dir.exists():
    print("Папка репозитория уже существует:", repo_dir)
else:
    subprocess.run(["git", "clone", repo_url, str(repo_dir)], check=True)
    print("Репозиторий загружен.")

if repo_dir.exists():
    for item in sorted(repo_dir.iterdir()):
        print(item.name)

# задание 3. три вида графиков matplotlib

languages = ["Python", "C++", "Java", "JavaScript", "C#"]
values = [18, 10, 7, 5, 4]

plt.figure(figsize=(7, 4))
plt.bar(languages, values, color=["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"])
plt.title("Условный пример: языки программирования")
plt.xlabel("Язык")
plt.ylabel("Количество")
plt.grid(axis="y", alpha=0.3)
plt.show()

activities = ["Сон", "Занятия", "Дорога", "Домашние задания", "Отдых"]
hours = [8, 7, 2, 3, 4]

plt.figure(figsize=(6, 6))
plt.pie(hours, labels=activities, autopct="%1.1f%%", startangle=90)
plt.title("Условное распределение времени за сутки")
plt.show()

rng = np.random.default_rng(7)
heights = rng.normal(loc=172, scale=8, size=1000)

plt.figure(figsize=(7, 4))
plt.hist(heights, bins=25, color="#55a868", edgecolor="black")
plt.title("Условное распределение роста")
plt.xlabel("Рост, см")
plt.ylabel("Количество")
plt.grid(axis="y", alpha=0.3)
plt.show()
print("Среднее:", round(heights.mean(), 1), "см")

# дополнение: трёхмерный график

x = np.linspace(-5, 5, 80)
y = np.linspace(-5, 5, 80)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure(figsize=(8, 5))
ax = fig.add_subplot(111, projection="3d")
surface = ax.plot_surface(X, Y, Z, cmap="viridis")
fig.colorbar(surface, ax=ax, shrink=0.6, label="z")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
ax.set_title("Поверхность функции")
plt.show()

# задание 4. библиотека math
#
# номер в журнале — 7. память телефона — 256 гб.

print("Число Эйлера:", math.e)
print("Число Пи:", math.pi)
print("nan:", math.nan)
print("Проверка nan:", math.isnan(math.nan))

journal_number = 7
phone_memory_gb = 256

print(f"Факториал числа {journal_number}:", math.factorial(journal_number))
print(f"НОД чисел {journal_number} и {phone_memory_gb}:", math.gcd(journal_number, phone_memory_gb))

# задание 5. фигура средствами matplotlib

from matplotlib.patches import Circle, Polygon, Rectangle

fig, ax = plt.subplots(figsize=(8, 6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 9)
ax.set_aspect("equal")
ax.axis("off")

ax.add_patch(Rectangle((0, 0), 12, 3, color="#82b366"))
ax.add_patch(Polygon([(4, 3), (8, 3), (7.2, 6), (4.8, 6)], color="#d9b36c"))
ax.add_patch(Rectangle((4, 3), 4, 3, color="#f4dfb3", ec="#704b32", lw=2))
ax.add_patch(Polygon([(3.5, 6), (6, 8), (8.5, 6)], color="#b84a3a", ec="#704b32", lw=2))
ax.add_patch(Rectangle((5.55, 3), 0.9, 1.7, color="#80502f"))
for x0 in (4.45, 6.65):
    ax.add_patch(Rectangle((x0, 4.5), 0.8, 0.8, color="#c9e3ed", ec="#526b78", lw=2))
    ax.plot([x0 + 0.4, x0 + 0.4], [4.5, 5.3], color="#526b78")
    ax.plot([x0, x0 + 0.8], [4.9, 4.9], color="#526b78")
ax.add_patch(Rectangle((1.4, 1.1), 0.35, 2.2, color="#80502f"))
ax.add_patch(Circle((1.6, 4), 1.25, color="#4f9e58"))
ax.add_patch(Circle((10, 7.5), 0.65, color="#ffd24a"))
ax.set_title("Домик", fontsize=14)
plt.show()

# задание 6. fashion mnist

base_url = "https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/"
file_names = [
    "train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz",
    "t10k-images-idx3-ubyte.gz", "t10k-labels-idx1-ubyte.gz",
]
data_dir = Path("/content/fashion_mnist")
data_dir.mkdir(parents=True, exist_ok=True)

for name in file_names:
    path = data_dir / name
    if not path.exists():
        print("Скачиваю", name)
        urllib.request.urlretrieve(base_url + name, path)

print("Файлы датасета готовы:", len(list(data_dir.glob("*.gz"))))

def load_images(path):
    with gzip.open(path, "rb") as file:
        magic, count, rows, columns = struct.unpack(">IIII", file.read(16))
        if magic != 2051:
            raise ValueError("Неожиданный заголовок файла изображений")
        images = np.frombuffer(file.read(), dtype=np.uint8)
        return images.reshape(count, rows, columns)


def load_labels(path):
    with gzip.open(path, "rb") as file:
        magic, count = struct.unpack(">II", file.read(8))
        if magic != 2049:
            raise ValueError("Неожиданный заголовок файла меток")
        return np.frombuffer(file.read(), dtype=np.uint8)


X_train_img = load_images(data_dir / file_names[0])
y_train = load_labels(data_dir / file_names[1])
X_test_img = load_images(data_dir / file_names[2])
y_test = load_labels(data_dir / file_names[3])

print("Обучающие изображения:", X_train_img.shape)
print("Тестовые изображения:", X_test_img.shape)

class_names = [
    "футболка/топ", "брюки", "пуловер", "платье", "пальто",
    "сандалии", "рубашка", "кроссовки", "сумка", "ботильоны",
]

fig, axes = plt.subplots(2, 5, figsize=(10, 5))
for class_id, ax in enumerate(axes.flat):
    index = int(np.where(y_train == class_id)[0][0])
    ax.imshow(X_train_img[index], cmap="gray")
    ax.set_title(f"{class_id}: {class_names[class_id]}", fontsize=9)
    ax.axis("off")
plt.tight_layout()
plt.show()

X_train = X_train_img.reshape(len(X_train_img), -1).astype("float32") / 255.0
X_test = X_test_img.reshape(len(X_test_img), -1).astype("float32") / 255.0

model_fashion = MLPClassifier(
    hidden_layer_sizes=(128,),
    activation="relu",
    solver="adam",
    max_iter=20,
    early_stopping=True,
    n_iter_no_change=4,
    random_state=7,
    verbose=True,
)
model_fashion.fit(X_train, y_train)

accuracy = model_fashion.score(X_test, y_test)
print(f"Точность на тестовой выборке: {accuracy:.3f} ({accuracy * 100:.1f}%)")
print("Итераций обучения:", model_fashion.n_iter_)

rng = np.random.default_rng(7)
sample_indices = rng.choice(len(X_test), size=12, replace=False)
predictions = model_fashion.predict(X_test[sample_indices])

fig, axes = plt.subplots(3, 4, figsize=(10, 7))
for ax, index, predicted in zip(axes.flat, sample_indices, predictions):
    actual = y_test[index]
    ax.imshow(X_test_img[index], cmap="gray")
    ax.set_title(f"Правильно: {class_names[actual]}\nМодель: {class_names[predicted]}", fontsize=8)
    ax.axis("off")
plt.tight_layout()
plt.show()

y_pred = model_fashion.predict(X_test)
cm = confusion_matrix(y_test, y_pred)

fig, ax = plt.subplots(figsize=(8, 7))
display = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_names)
display.plot(ax=ax, cmap="Blues", xticks_rotation=45, colorbar=False)
plt.title("Fashion MNIST: матрица ошибок")
plt.tight_layout()
plt.show()

print(classification_report(y_test, y_pred, target_names=class_names, digits=2))

# использованные библиотеки
#
# - NumPy — массивы и вычисления.
# - Matplotlib — построение графиков.
# - scikit-learn — линейная регрессия, классификация и метрики.
# - math — математические функции.
# - urllib, gzip, struct — загрузка и чтение fashion mnist.
# - pathlib, subprocess — работа с папками и github.
