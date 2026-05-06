import math
from PIL import Image
import os


def get_range(d):
    ranges = [
        (0, 7), (8, 15), (16, 31),
        (32, 63), (64, 127), (128, 255)
    ]
    for l, u in ranges:
        if abs(d) >= l and abs(d) <= u:
            return l, u
    return None, None


def is_png(path):
    return path.lower().endswith(".png")


def calculate_capacity(img):
    pixels = img.load()
    width, height = img.size

    capacity = 0

    for y in range(height):
        for x in range(0, width - 1, 2):
            r1, _, _ = pixels[x, y]
            r2, _, _ = pixels[x + 1, y]

            d = r2 - r1
            l, u = get_range(d)

            if l is None:
                continue

            n = int(math.log2(u - l + 1))
            capacity += n

    return capacity


def encode_image(input_path, output_path, message):
    if not is_png(input_path):
        print("Помилка: файл має бути PNG!")
        return

    img = Image.open(input_path)
    pixels = img.load()
    width, height = img.size

    binary = ''.join(format(ord(c), '08b') for c in message)
    binary += '00000000'  # стоп-символ

    capacity = calculate_capacity(img)

    print(f"Ємність: {capacity} біт")
    print(f"Потрібно: {len(binary)} біт")

    if len(binary) > capacity:
        print("Повідомлення занадто велике!")
        return

    index = 0
    total_bits = len(binary)

    for y in range(height):
        for x in range(0, width - 1, 2):
            if index >= total_bits:
                img.save(output_path)
                print("Повідомлення закодовано!")
                return

            r1, g1, b1 = pixels[x, y]
            r2, g2, b2 = pixels[x + 1, y]

            d = r2 - r1
            l, u = get_range(d)

            if l is None:
                continue

            n = int(math.log2(u - l + 1))

            bits = binary[index:index + n]
            if len(bits) < n:
                bits = bits.ljust(n, '0')

            b_val = int(bits, 2)

            d_new = l + b_val
            m = d_new - abs(d)

            if d >= 0:
                r1_new = r1 - m // 2
                r2_new = r2 + (m - m // 2)
            else:
                r1_new = r1 + m // 2
                r2_new = r2 - (m - m // 2)

            shift = 0

            if r1_new < 0:
                shift = -r1_new
            elif r2_new < 0:
                shift = -r2_new
            elif r1_new > 255:
                shift = 255 - r1_new
            elif r2_new > 255:
                shift = 255 - r2_new

            if shift != 0:
                r1_new += shift
                r2_new += shift

            pixels[x, y] = (r1_new, g1, b1)
            pixels[x + 1, y] = (r2_new, g2, b2)

            index += n

def decode_image(input_path):
    if not is_png(input_path):
        print("Помилка: файл має бути PNG!")
        return

    img = Image.open(input_path)
    pixels = img.load()
    width, height = img.size

    bits = ""

    for y in range(height):
        for x in range(0, width - 1, 2):
            r1, _, _ = pixels[x, y]
            r2, _, _ = pixels[x + 1, y]

            d = r2 - r1
            l, u = get_range(d)

            if l is None:
                continue

            n = int(math.log2(u - l + 1))

            b = abs(d) - l
            bits += format(b, f'0{n}b')

    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]
        if byte == "00000000":
            break
        chars.append(chr(int(byte, 2)))

    message = ''.join(chars)

    print("Декодоване повідомлення:")
    print(message)


if __name__ == "__main__":
    mode = input(
        "1 - Закодувати\n"
        "2 - Декодувати\n"
        "Вибір: "
    )

    if mode == "1":
        filename = input("Ім'я файлу (з папки download): ")
        message = input("Введіть повідомлення: ")

        input_path = os.path.join("download", filename)
        output_path = os.path.join("result", "encoded_" + filename)

        encode_image(input_path, output_path, message)

    elif mode == "2":
        filename = input("Ім'я файлу (з папки result): ")

        input_path = os.path.join("result", filename)
        decode_image(input_path)