import os
import wave
import numpy as np
import matplotlib.pyplot as plt

END_MARKER = "1111111111111110"

def text_to_binary(text):
    return ''.join(format(byte, '08b') for byte in text.encode('utf-8'))


def binary_to_text(binary):
    bytes_list = []

    for i in range(0, len(binary), 8):
        byte = binary[i:i + 8]
        if len(byte) == 8:
            bytes_list.append(int(byte, 2))

    return bytes(bytes_list).decode('utf-8', errors='ignore')


def is_wav_file(filepath):
    return filepath.lower().endswith(".wav")


def encode_message(input_path, output_path, message):
    with wave.open(input_path, 'rb') as audio:
        params = audio.getparams()
        frames = bytearray(audio.readframes(audio.getnframes()))

    binary_message = text_to_binary(message) + END_MARKER

    if len(binary_message) > len(frames):
        print("Повідомлення занадто велике")
        return

    for i in range(len(binary_message)):
        frames[i] = (frames[i] & 0b11111110) | int(binary_message[i])

    with wave.open(output_path, 'wb') as out:
        out.setparams(params)
        out.writeframes(frames)

    print("Успішно закодовано")


def decode_message(input_path):
    with wave.open(input_path, 'rb') as audio:
        frames = bytearray(audio.readframes(audio.getnframes()))

    binary_data = ""

    for byte in frames:
        binary_data += str(byte & 1)

    end_index = binary_data.find(END_MARKER)

    if end_index == -1:
        print("Повідомлення не знайдено")
        return

    hidden_binary = binary_data[:end_index]
    message = binary_to_text(hidden_binary)

    print("Повідомлення:")
    print(message)


def plot_comparison(file1, file2):
    def read_signal(file_path):
        with wave.open(file_path, 'rb') as audio:
            frames = audio.readframes(audio.getnframes())
            sample_rate = audio.getframerate()
            n_channels = audio.getnchannels()

        signal = np.frombuffer(frames, dtype=np.int16)

        if n_channels == 2:
            signal = signal[::2]

        time = np.linspace(0, len(signal) / sample_rate, num=len(signal))
        return time, signal

    time1, signal1 = read_signal(file1)
    time2, signal2 = read_signal(file2)

    # 2 графіки
    plt.figure(figsize=(12, 6))

    # верхній графік
    plt.subplot(2, 1, 1)
    plt.plot(time1, signal1)
    plt.title("Оригінальний сигнал")
    plt.xlabel("Час (с)")
    plt.ylabel("Амплітуда")
    plt.grid()

    # нижній графік
    plt.subplot(2, 1, 2)
    plt.plot(time2, signal2)
    plt.title("Сигнал з прихованим повідомленням")
    plt.xlabel("Час (с)")
    plt.ylabel("Амплітуда")
    plt.grid()

    plt.tight_layout()
    plt.show()

def main():
    while True:
        print("\n===== МЕНЮ =====")
        print("1 - Закодувати повідомлення")
        print("2 - Декодувати повідомлення")
        print("0 - Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            filename = input("Введіть ім'я WAV файлу (з папки download): ")
            input_path = os.path.join("download", filename)

            if not os.path.exists(input_path):
                print("Файл не знайдено")
                continue

            if not is_wav_file(input_path):
                print("Файл має бути у форматі WAV")
                continue

            message = input("Введіть текст для приховування: ")

            output_filename = "encoded_" + filename
            output_path = os.path.join("result", output_filename)

            encode_message(input_path, output_path, message)

            plot_comparison(input_path, output_path)



        elif choice == "2":
            filename = input("Введіть ім'я WAV файлу (з папки result): ")

            if os.path.exists(os.path.join("result", filename)):
                input_path = os.path.join("result", filename)
            else:
                input_path = os.path.join("download", filename)

            if not os.path.exists(input_path):
                print("Файл не знайдено")
                continue

            if not is_wav_file(input_path):
                print("Файл має бути у форматі WAV")
                continue

            decode_message(input_path)

        elif choice == "0":
            print("Вихід...")
            break

        else:
            print("Невірний вибір")


if __name__ == "__main__":
    main()