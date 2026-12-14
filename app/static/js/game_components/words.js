// Handle gameplay of scoring words
// Including input bar / callbacks, displaying words found

import { boardElement } from "./board";
import { submitWord } from "../api/game_api";

const wordInputElement = document.getElementById("word-input");

let isInWordPhase = false;

export function startWordPhase() {
    isInWordPhase = true;

    wordInputElement.addEventListener("input", handleInputChanged);
    wordInputElement.addEventListener("keydown", handleInputSubmit);

}

export function endWordPhase() {  
    isInWordPhase = false;
    
    wordInputElement.removeEventListener("input", handleInputChanged);
    wordInputElement.removeEventListener("keydown", handleInputSubmit);
}


function handleInputChanged() {
    let timeout;

    clearTimeout(timeout);

    timeout = setTimeout(() => {
        searchWord(wordInputElement.value);
    }, 50);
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

    if (!result.isWordValid) {
        displayWordInvalid(word, result.invalidReason);
        return;
    }

    addToWordsFound(word, result.points, result.rarity);

}

function displayWordInvalid(word, invalidReason) {

}

function addToWordsFound(word, points, rarity) {
    
}
