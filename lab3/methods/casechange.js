import { textToBinary, binaryToText } from './utils.js';

// маркер кінця
const END_MARKER = '1111111111111110';

export function encodeCase(container, secret) {
    let binary = textToBinary(secret) + END_MARKER;

    let chars = container.toLowerCase().split('');

    let letterIndexes = [];
    chars.forEach((c, i) => {
        if (/[a-zа-яіїєґ]/i.test(c)) {
            letterIndexes.push(i);
        }
    });

    if (binary.length > letterIndexes.length) {
        throw new Error('Контейнер замалий для цього повідомлення');
    }

    for (let i = 0; i < binary.length; i++) {
        let idx = letterIndexes[i];

        if (binary[i] === '1') {
            chars[idx] = chars[idx].toUpperCase();
        } else {
            chars[idx] = chars[idx].toLowerCase();
        }
    }

    return {
        binary,
        stegoText: chars.join('')
    };
}


export function decodeCase(stegoText) {
    let binary = '';

    for (let char of stegoText) {
        if (/[a-zа-яіїєґ]/i.test(char)) {
            if (char === char.toUpperCase()) {
                binary += '1';
            } else {
                binary += '0';
            }
        }
    }

    const endIndex = binary.indexOf(END_MARKER);
    if (endIndex === -1) {
        return { binary, text: 'Маркер не знайдено' };
    }

    const cleanBinary = binary.slice(0, endIndex);
    const text = binaryToText(cleanBinary);

    return {
        binary: cleanBinary,
        text
    };
}


