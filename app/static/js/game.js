import { startSwapPhase, endSwapPhase } from "./game_components/swaps";
import { startWordPhase, endWordPhase} from "./game_components/words";
import { renderPath, clearPath } from "./game_components/connections";

export const GAME_SESSION = gameContainer.dataset.gameSession;
export const GAME_SESSION_ID = Number(gameContainer.dataset.gameSession.id);

export function initializeGame() {
    startSwapPhase(GAME_SESSION.swapPool, GAME_SESSION.swapsRemaining, onSwapPhaseEnd);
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