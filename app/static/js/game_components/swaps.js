// Manage the swap phase at the beginning of the game
// Includes selecting tiles and pressing swap button

import { boardElement, updateBoard} from "./board.js";

const swapPoolElement = document.getElementById("swap-pool");
const swapsRemainingElement = document.getElementById("swaps-remaining");
const swapButtonElement = document.getElementById("swap-button");

let isInSwapPhase = false;

let selectedBoardTile = null;
let selectedSwapTile = null;

export function startSwapPhase(gameSessionId, initialPool, swapsRemaining, onPhaseEndCallback) {
    isInSwapPhase = true;

    boardElement.addEventListener("click", (event) => handleBoardClicked)

    swapPoolElement.addEventListener("click", (event) => handleSwapPoolClicked)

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


}

export function endSwapPhase() {
    isInSwapPhase = false;


}

async function handleBoardClicked(event) {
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
}

async function handleSwapPoolClicked(event) {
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

