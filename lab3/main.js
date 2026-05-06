import { encodeZeroWidth, decodeZeroWidth } from './methods/zerolength.js';
import { encodeCase, decodeCase } from './methods/casechange.js';
import { encodeSpaces, decodeSpaces } from './methods/spacemanipulate.js';
import { encodeColor, decodeColor } from './methods/colorchange.js';



const encodeBtn = document.getElementById('encodeBtn');
const decodeBtn = document.getElementById('decodeBtn');

const secretInput = document.getElementById('secretText');
const containerInput = document.getElementById('containerText');
const fileInput = document.getElementById('fileInput');

const resultDiv = document.getElementById('result');
const intermediateDiv = document.getElementById('intermediate');

function getSelectedMethod() {
    const selected = document.querySelector('input[name="method"]:checked');
    return selected ? selected.value : null;
}

function downloadFile(content, filename = 'stego.txt') {
    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);

    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();

    URL.revokeObjectURL(url);
}

encodeBtn.addEventListener('click', () => {
    const method = getSelectedMethod();

    const secret = secretInput.value;
    const container = containerInput.value;

    if (!method) {
        alert('Оберіть метод');
        return;
    }

    if (!secret || !container) {
        alert('Заповніть всі поля');
        return;
    }

    let result;

    try {
        if (method === 'zero') {
            result = encodeZeroWidth(container, secret);
        }
        if (method === 'case') {
            result = encodeCase(container, secret);
        }
        if (method === 'space') {
            result = encodeSpaces(container, secret);
        }
        if (method === 'color') {
            result = encodeColor(container, secret);
        }
    } catch (e) {
        alert(e.message);
        return;
    }

    intermediateDiv.textContent =
        'Бінарний вигляд:\n' + result.binary;

    resultDiv.textContent =
        'Стеготекст:\n' + result.stegoText;

    let filename = `results_${method}.txt`;

    if (method === "color") {
        filename = `results_${method}.html`;
    }

    downloadFile(result.stegoText, filename);

});

decodeBtn.addEventListener('click', () => {
    const method = getSelectedMethod();

    const file = fileInput.files[0];

    if (!method) {
        alert('Оберіть метод');
        return;
    }

    if (!file) {
        alert('Оберіть файл');
        return;
    }

    const reader = new FileReader();

    reader.onload = function (e) {
        const content = e.target.result;

        let result;

        if (method === 'zero') {
            result = decodeZeroWidth(content);
        }
        if (method === 'case') {
            result = decodeCase(content);
        }
        if (method === 'space') {
            result = decodeSpaces(content);
        }
        if (method === 'color') {
            result = decodeColor(content);
        }

        intermediateDiv.textContent =
            'Бінарний вигляд:\n' + result.binary;

        resultDiv.textContent =
            'Вилучене повідомлення:\n' + result.text;
    };

    reader.readAsText(file);
});