from PIL import Image
import os

DOWNLOAD_FOLDER = "download"
RESULT_FOLDER = "result"

SUPPORTED_FORMATS = (".png", ".bmp")

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


def normalize_filename(filename):
    name, ext = os.path.splitext(filename)

    if ext == "":
        filename = filename + ".png"
        ext = ".png"

    if ext.lower() not in SUPPORTED_FORMATS:
        print("Підтримуються тільки формати PNG або BMP.")
        return None

    return filename


def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)


def hide_text():
    filename = input("Введіть назву файлу (PNG або BMP) з папки download: ")

    filename = normalize_filename(filename)
    if filename is None:
        return

    image_path = os.path.join(DOWNLOAD_FOLDER, filename)

    if not os.path.exists(image_path):
        print("Файл не знайдено у папці download!")
        return

    text = input("Введіть текст для приховування: ")

    image = Image.open(image_path).convert("RGB")
    pixels = image.load()

    binary_text = text_to_binary(text)
    binary_text += '1111111111111110'  # маркер кінця

    width, height = image.size
    capacity = width * height * 3

    if len(binary_text) > capacity:
        print("Помилка! Текст занадто довгий для цього зображення.")
        return

    index = 0

    for y in range(height):
        for x in range(width):
            if index >= len(binary_text):
                break

            r, g, b = pixels[x, y]

            if index < len(binary_text):
                r = (r & ~1) | int(binary_text[index])  
                index += 1
            if index < len(binary_text):
                g = (g & ~1) | int(binary_text[index])
                index += 1
            if index < len(binary_text):
                b = (b & ~1) | int(binary_text[index])
                index += 1

            pixels[x, y] = (r, g, b)

        if index >= len(binary_text):
            break

    output_name = f"encoded_{filename}"
    output_path = os.path.join(RESULT_FOLDER, output_name)

    image.save(output_path)

    print("\nТекст успішно приховано.")
    print(f"Зображення збережено у папці result як: {output_name}")


def extract_text():
    filename = input("Введіть назву файлу (PNG або BMP) з папки result: ")

    filename = normalize_filename(filename)
    if filename is None:
        return

    image_path = os.path.join(RESULT_FOLDER, filename)

    if not os.path.exists(image_path):
        print("Файл не знайдено у папці result!")
        return

    image = Image.open(image_path).convert("RGB")
    pixels = image.load()

    width, height = image.size
    binary_data = ""

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

    end_marker = '1111111111111110'
    end_index = binary_data.find(end_marker)

    if end_index == -1:
        print("Приховане повідомлення не знайдено.")
        return

    binary_data = binary_data[:end_index]
    text = binary_to_text(binary_data)

    print("\nВилучений текст:")
    print(text)


def compare_images():
    original_name = normalize_filename(
        input("Назва оригінального файлу (PNG/BMP) з download: ")
    )

    encoded_name = normalize_filename(
        input("Назва зміненого файлу (PNG/BMP) з result: ")
    )

    if original_name is None or encoded_name is None:
        return

    original_path = os.path.join(DOWNLOAD_FOLDER, original_name)
    encoded_path = os.path.join(RESULT_FOLDER, encoded_name)

    if not os.path.exists(original_path) or not os.path.exists(encoded_path):
        print("Один із файлів не знайдено.")
        return

    img1 = Image.open(original_path).convert("RGB")
    img2 = Image.open(encoded_path).convert("RGB")

    if img1.size != img2.size:
        print("Зображення мають різні розміри!")
        return

    width, height = img1.size
    diff_count = 0

    for y in range(height):
        for x in range(width):
            if img1.getpixel((x, y)) != img2.getpixel((x, y)):
                diff_count += 1

    total_pixels = width * height
    percent = diff_count / total_pixels * 100

    print(f"\nКількість змінених пікселів: {diff_count}")
    print(f"Відсоток змінених пікселів: {percent:.6f}%")


def main():
    print("Програма підтримує формати PNG та BMP.")

    while True:
        print("\n1 - Приховати текст")
        print("2 - Вилучити текст")
        print("3 - Порівняти зображення")
        print("0 - Вихід")

        choice = input("Оберіть опцію: ")

        if choice == "1":
            hide_text()
        elif choice == "2":
            extract_text()
        elif choice == "3":
            compare_images()
        elif choice == "0":
            break
        else:
            print("Невірна опція!")


if __name__ == "__main__":
    main()