export function textToBinary(text) {
    const encoder = new TextEncoder();
    const bytes = encoder.encode(text);

    return Array.from(bytes)
        .map(byte => byte.toString(2).padStart(8, '0'))
        .join('');
}

export function binaryToText(binary) {
    const bytes = [];

    for (let i = 0; i < binary.length; i += 8) {
        const byte = binary.slice(i, i + 8);
        if (byte.length === 8) {
            bytes.push(parseInt(byte, 2));
        }
    }

    const decoder = new TextDecoder();
    return decoder.decode(new Uint8Array(bytes));
}


