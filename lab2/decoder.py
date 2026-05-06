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

P1_new = int(input("Введіть P1': "))
P2_new = int(input("Введіть P2': "))

print("\n=== ДЕКОДУВАННЯ ===")

d = P2_new - P1_new
print(f"d' = {d}")

l, u = get_range(d)
if l is None:
    print("Помилка діапазону")
    exit()

print(f"Діапазон: [{l}, {u}]")

n = int(math.log2(u - l + 1))
print(f"n = {n}")

b = abs(d) - l
print(f"Витягнуте число: {b}")

bits = format(b, f'0{n}b')
print(f"Біти: {bits}")