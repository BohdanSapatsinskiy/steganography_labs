import math

def get_range(d):
    ranges = [
        (0, 7), (8, 15), (16, 31),
        (32, 63), (64, 127), (128, 255)
    ]
    for l, u in ranges:
        if abs(d) >= l and abs(d) <= u:
            return l, u
    return None, None

P1 = int(input("Введіть P1: "))
P2 = int(input("Введіть P2: "))
char = input("Введіть символ: ")

ascii_val = ord(char)
binary = format(ascii_val, '08b')

print("\n=== КОДУВАННЯ (з підгонкою) ===")
print(f"Символ: {char}")
print(f"ASCII: {ascii_val}")
print(f"Binary: {binary}")

d = P2 - P1
print(f"\nd = {d}")

l, u = get_range(d)

if l is None:
    print("Помилка діапазону")
    exit()

print(f"Діапазон: [{l}, {u}]")

n = int(math.log2(u - l + 1))
print(f"n = {n}")

bits = binary[:n]
b_val = int(bits, 2)

print(f"\n--- Використовуємо n = {n} ---")
print(f"Біти: {bits}")

d_new = l + b_val
print(f"d' = {d_new}")

m = d_new - abs(d)
print(f"m = {m}")

if d >= 0:
    P1_new = P1 - m // 2
    P2_new = P2 + (m - m // 2)
else:
    P1_new = P1 + m // 2
    P2_new = P2 - (m - m // 2)

# підгонка обох пікселів до меж [0,255]
adjusted = False

shift = 0
if P1_new < 0:
    shift = -P1_new
elif P2_new < 0:
    shift = -P2_new
elif P1_new > 255:
    shift = 255 - P1_new
elif P2_new > 255:
    shift = 255 - P2_new

if shift != 0:
    print(f"P1' = {P1_new}")
    print(f"P2' = {P2_new}")
    
    P1_new += shift
    P2_new += shift
    adjusted = True

    print("!!!Вийшли за межі [0,255], підженемо під діапазон!!!")

print(f"P1' = {P1_new}")
print(f"P2' = {P2_new}")
print("\nУспішно закодовано! Значення для декодування:")
print(f"{P1_new} {P2_new}")