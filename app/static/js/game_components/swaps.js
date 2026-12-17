// Manage the swap phase at the beginning of the game
// Includes selecting tiles, rendering the swap pool and pressing the swap button

import { boardElement, updateBoard} from "./board.js";
import { makeSwap } from "../api/game_api.js";

const swapPoolElement = document.getElementById("swap-pool");
const swapsRemainingElement = document.getElementById("swaps-remaining");
const swapButtonElement = document.getElementById("swap-button");

let isInSwapPhase = false;

let selectedBoardTile = null;
let selectedSwapTile = null;

// Callbacks
let onPhaseEndCallback = null;

export function startSwapPhase(initialPool, swapsRemaining, onPhaseEnd) {
    isInSwapPhase = true;
    onPhaseEndCallback = onPhaseEnd;

    // TODO: Show the swap elements
    updateSwapPool(initialPool);
    updateSwapsRemaining(swapsRemaining);

    boardElement.addEventListener("click", handleBoardClicked);
    swapPoolElement.addEventListener("click", handleSwapPoolClicked);
    swapButtonElement.addEventListener("click", handleSwapExecute);
}

export function endSwapPhase() {
    isInSwapPhase = false;

    // TODO: Hide the swap elements

    boardElement.removeEventListener("click", handleBoardClicked);
    swapPoolElement.removeEventListener("click", handleSwapPoolClicked);
    swapButtonElement.removeEventListener("click", handleSwapExecute);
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

async function handleSwapExecute() {
    if (!selectedBoardTile || !selectedSwapTile) {
        return;
    }

    const response = makeSwap(
        Number(selectedBoardTile.dataset.x), 
        Number(selectedBoardTile.dataset.y),
        Number(selectedSwapTile.dataset.index)
    );

    const result = await response;

    if (!response.ok) {
        alert(result.error);
        return;
    }
    
    // Update board and swap pool
    updateBoard(result.board);
    updateSwapPool(result.swap_pool);
    updateSwapsRemaining(result.swaps_remaining);

    deselectAll();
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

function deselectAll() {
    selectedBoardTile = null;
    selectedSwapTile = null;

    selectedElements = document.querySelectorAll(`.game-tile.selected`);
    selectedElements.forEach((element) => {
        element.classList.remove("selected");
    });
}
