// Handle gameplay of swapping tiles at the beginning of the game
// Render the swap pool
// Detect board tile and swap pool clicks
// Complete swaps

let selectedTiles = [];

export function initializeSelection(callbacks) {
    callbacks.onSelectionChanged(selectedTiles);

}