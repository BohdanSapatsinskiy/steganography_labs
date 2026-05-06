import { textToBinary, binaryToText } from './utils.js';

const SPACE = ' ';        // 0
const NBSP = '\u00A0';    // 1

// маркер кінця
const END_MARKER = '1111111111111110';

export function encodeSpaces(container, secret) {
    const binary = textToBinary(secret) + END_MARKER;

    let chars = container.split('');

    let spaceIndexes = [];
    chars.forEach((c, i) => {
        if (c === SPACE) {
            spaceIndexes.push(i);
        }
    });

    if (binary.length > spaceIndexes.length) {
        throw new Error('Недостатньо пробілів у контейнері');
    }

    for (let i = 0; i < binary.length; i++) {
        const idx = spaceIndexes[i];

        if (binary[i] === '1') {
            chars[idx] = NBSP;
        } else {
            chars[idx] = SPACE;
        }
    }

    return {
        binary,
        stegoText: chars.join('')
    };
}

export function decodeSpaces(stegoText) {
    let binary = '';

    for (let char of stegoText) {
        if (char === SPACE) binary += '0';
        if (char === NBSP) binary += '1';
    }

    // шукаємо маркер
    const endIndex = binary.indexOf(END_MARKER);

    if (endIndex === -1) {
        return {
            binary,
            text: 'Маркер не знайдено'
        };
    }

    const cleanBinary = binary.slice(0, endIndex);
    const text = binaryToText(cleanBinary);

    return {
        binary: cleanBinary,
        text
    };
}