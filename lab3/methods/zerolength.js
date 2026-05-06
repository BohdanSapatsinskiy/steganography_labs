import {textToBinary, binaryToText} from './utils.js';

const ZWSP = '\u200B'; // 1
const ZWNJ = '\u200C'; // 0

export function encodeZeroWidth(container, secret) {
    const binary = textToBinary(secret);

    let hidden = '';
    for (let bit of binary) {
        hidden += bit === '1' ? ZWSP : ZWNJ;
    }

    const stegoText = hidden + container;

    return {
        binary,
        stegoText
    };
}

export function decodeZeroWidth(stegoText) {
    let binary = '';

    for (let char of stegoText) {
        if (char === ZWSP) binary += '1';
        if (char === ZWNJ) binary += '0';
    }

    const text = binaryToText(binary);

    return {
        binary,
        text
    };
}