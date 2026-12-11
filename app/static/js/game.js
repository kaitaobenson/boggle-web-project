import { initializeSelection } from "./game_components/selection.js";
import { updateConnections } from "./game_components/connections.js"
import { checkWord } from "./api/game_api.js"

export function initializeGame() {

    initializeSelection({
        onSelectionChanged: async(selectedTiles) => {
            
            updateConnections(selectedTiles);

            const word = getWordFromTiles(selectedTiles);

            const result = await checkWord(word);

            updateWordDisplay(word);
        }
    })
}

const GAME_SESSION = gameContainer.dataset.gameSesssion
const GAME_SESSION_ID = Number(gameContainer.dataset.gameSessionId)


console.log("JAVASCRIPT FILE LOADED")

const gameContainer = document.getElementById("game-container");
const boardElement = document.getElementById("game-board");

const swapPoolElement = document.getElementById("swap-pool");
const swapsRemainingElement = document.getElementById("swaps-remaining");
const swapButtonElement = document.getElementById("swap-button");

const wordInputElement = document.getElementById("word-input");


let selectedBoardTile = null;
boardElement.addEventListener("click", (event) => {
    const tile = event.target.closest(".game-tile");

    if (!tile) { return; }

    // Remove previously selected tile
    if (selectedBoardTile) {
        selectedBoardTile.classList.remove("selected");
    }

    // Toggle selection
    if (selectedBoardTile === tile) {
        selectedBoardTile = null;
        return;
    }

    selectedBoardTile = tile;
    selectedBoardTile.classList.add("selected");
})

let selectedSwapTile = null;
swapPoolElement.addEventListener("click", (event) => {
    const tile = event.target.closest(".game-tile");
    
    if (!tile) { return; }

    // Remove previously selected tile
    if (selectedSwapTile) {
        selectedSwapTile.classList.remove("selected");
    }

    // Toggle selection
    if (selectedSwapTile === tile) {
        selectedSwapTile = null;
        return;
    }

    selectedSwapTile = tile;
    selectedSwapTile.classList.add("selected");
})

swapButtonElement.addEventListener("click", async() => {
    if (!selectedBoardTile || !selectedSwapTile) {
        return;
    }

    const response = await fetch("/make-swap", {
        method: "POST",
        headers: {
            "Content-Type" : "application/json"
        },
        body: JSON.stringify({
            game_session_id: GAME_SESSION_ID,
            x: Number(selectedBoardTile.dataset.x),
            y: Number(selectedBoardTile.dataset.y),
            pool_index: Number(selectedSwapTile.dataset.index)
        })
    });

    const result = await response.json();

    if (!response.ok) {
        alert(result.error);
        return;
    }
    
    // update board and swap pool
    updateBoard(result.board);
    updateSwapPool(result.swap_pool);
    updateSwapsRemaining(result.swaps_remaining);

    selectedBoardTile = null;
    selectedSwapTile = null;
})

let timeout;
wordInputElement.addEventListener("input", () => {
    console.log("INPUT EVENT FIRED: ", wordInputElement.value)

    clearTimeout(timeout);

    timeout = setTimeout(() => {
        searchWord(wordInputElement.value);
    }, 50);
})

wordInputElement.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        event.preventDefault();
        submitWord(wordInputElement.value);
    }
})

async function searchWord(word) {
    if (!word) {
        clearHighlights();
        return;
    }

    const response = await fetch("/check-word", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            word: word,
            game_session_id: GAME_SESSION_ID
        })
    });

    const result = await response.json();

    console.log("BACKEND RESULT: ", result)

    clearHighlights();

    if (result.path !== null) {
        highlightPath(result.path);
    }
}

async function submitWord(word) {
}


function updateBoard(newBoard) {
    boardElement.replaceChildren();

    newBoard.forEach((row, y) => {
        row.forEach((letter, x) => {
            const tile = document.createElement("div");
            tile.className = "game-tile";
            tile.textContent = letter;
            tile.dataset.x = x;
            tile.dataset.y = y;
            boardElement.appendChild(tile);
        });
    });
}

function updateSwapPool(newSwapPool) {
    swapPoolElement.replaceChildren();

    newSwapPool.forEach((letter, index) => {
        const tile = document.createElement("div");
        tile.className = "game-tile";
        tile.textContent = letter;
        tile.dataset.index = index;
        swapPoolElement.appendChild(tile);
    });
}

function updateSwapsRemaining(newSwapsRemaining) {
    swapsRemainingElement.textContent = newSwapsRemaining;
}

function clearHighlights() {
    document.querySelectorAll(".highlighted")
    .forEach(tile => tile.classList.remove("highlighted"));
}

function highlightPath(path) {
    console.log("HIGHLIGHT PATH CALLED");
    console.log("PATH: ", path);
    for (const [x, y] of path) {
        const tile = document.querySelector(
            `.game-tile[data-x="${x}"][data-y="${y}"]`
        )
        
        if (tile) {
            tile.classList.add("highlighted");
        }
    }
}
