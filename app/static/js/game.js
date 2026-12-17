import { initialize } from "./game_components/board.js";
import { startSwapPhase, endSwapPhase } from "./game_components/swaps.js";
import { startWordPhase, endWordPhase} from "./game_components/words.js";
import { renderPath, clearPath } from "./game_components/connections.js";

console.log("JAVASCRIPT LOADED");

const GAME_SESSION_ELEMENT = document.querySelector('meta[name="game-data"]');

console.log(GAME_SESSION_ELEMENT.dataset.gameSession);

export const GAME_SESSION = JSON.parse(
    GAME_SESSION_ELEMENT?.dataset.gameSession ?? "null"
);


export const GAME_SESSION_ID = Number(GAME_SESSION?.id);

export function initializeGame() {
    // TODO ; clean up majic numers
    initialize(GAME_SESSION.currentBoard);
    startSwapPhase(GAME_SESSION.currentSwapPool, 3 - GAME_SESSION.swapsUsed, onSwapPhaseEnd);
}

function onSwapPhaseEnd() {
    endSwapPhase();
    startWordPhase(onPathFound);
}

function onPathFound(path) {
    renderPath(path)
}

initializeGame();
console.log("Type shi")