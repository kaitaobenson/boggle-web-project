// Handle gameplay of scoring words
// Including input bar / callbacks, displaying words found

import { boardElement } from "./board.js";
import { addWordToList } from "./words_list.js";
import { checkWord, submitWord } from "../api/game_api.js";

const wordInvalidMessageElement = document.getElementById("word-invalid-message");
const wordInputElement = document.getElementById("word-input");

let isInWordPhase = false;
// Calls when a path is updated on the board (after user input)
let onPathFoundCallback = null;
let debounceTimeout = null;

export function startWordPhase(onPathFound) {
    isInWordPhase = true;
    onPathFoundCallback = onPathFound;

    wordInputElement.addEventListener("input", handleInputChanged);
    wordInputElement.addEventListener("keydown", handleInputSubmit);

}

export function endWordPhase() {  
    isInWordPhase = false;
    onPathFoundCallback = null;
    
    wordInputElement.removeEventListener("input", handleInputChanged);
    wordInputElement.removeEventListener("keydown", handleInputSubmit);
}

// Return the path of the input on the board
async function handleInputChanged() {
    clearTimeout(debounceTimeout);

    const currentWord = wordInputElement.value.trim().toLowerCase();

    if (!currentWord) {
        //"?." makes sure it is called only if "onPathFoundCallback" is not null
        onPathFoundCallback?.(null);
        return;
    }

    debounceTimeout = setTimeout(async () => {
        if (!isInWordPhase) { return; }
        const result = await checkWord();
        onPathFoundCallback?.(result);
    }, 150);
}

async function handleInputSubmit(event) {
    if (event.key !== "Enter") { return; }

    event.preventDefault();
    const word = wordInputElement.value.trim().toLowerCase()
    if (!word) { return; }

    const response = await submitWord(word);
    const result = response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }

    if (!result.valid) {
        displayWordInvalid(word, result.message);
        return;
    }

    addWordToList(word, result.rarity, result.score);
}

function displayWordInvalid(word, message) {
    wordInvalidMessageElement.textContent = message;
}

