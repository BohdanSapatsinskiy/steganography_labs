import { textToBinary, binaryToText } from './utils.js';

// 1 - червоний
const COLOR_ONE = 'red';

// 0 - зелений
const COLOR_ZERO = 'green';

const END_MARKER = '1111111111111110';

function isLetter(char) {
    return /[a-zа-яіїєґ]/i.test(char);
}

export function encodeColor(container, secret) {
    const binary = textToBinary(secret) + END_MARKER;

    let resultHTML = '';
    let bitIndex = 0;

    const capacity = (container.match(/[a-zа-яіїєґ]/gi) || []).length;

    if (binary.length > capacity) {
        throw new Error('Недостатньо літер у контейнері');
    }

    for (let char of container) {
        if (isLetter(char) && bitIndex < binary.length) {
            const bit = binary[bitIndex];

            const color = bit === '1' ? COLOR_ONE : COLOR_ZERO;

            resultHTML += `<span style="color:${color}">${char}</span>`;
            bitIndex++;
        } else {
            resultHTML += char;
        }
    }

    return {
        binary,
        stegoText: resultHTML
    };
}

export function decodeColor(htmlText) {
    // парсимо HTML
    const parser = new DOMParser();
    const doc = parser.parseFromString(htmlText, 'text/html');

    let binary = '';

    const spans = doc.querySelectorAll('span');

    spans.forEach(span => {
        const color = span.style.color;

        if (color === 'red') binary += '1';
        if (color === 'green') binary += '0';
    });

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
