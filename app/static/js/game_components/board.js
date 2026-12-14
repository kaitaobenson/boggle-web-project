// Manage the board rendering
// Provide methods to access tile elements, tile values, tile coordinates

export const boardElement = document.getElementById("game-board");
const boardData = [];


export function initialize(initialBoardData) {
    updateBoard(initialBoardData);
}

export function updateBoard(newBoardData) {
    boardData = newBoardData;

    boardElement.replaceChildren();

    newBoardData.forEach((row, y) => {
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

export function getTileElement(x, y) {
    return document.querySelector(`[data-x]=${x}[data-y]=${y}`);
}

export function getTileData(x, y) {
    return boardData[y][x];
}

export function getTileCenterPosition(x, y, relativeTo = null) {
    const tile = getTileElement(x, y);
    const rect = tile.getBoundingClientRect();

    let xPos = rect.left + (rect.width / 2);
    let yPos = rect.top + (rect.height / 2);

    if (relativeTo) {
        const containerRect = relativeTo.getBoundingClientRect();
        xPos -= containerRect.left;
        yPos -= containerRect.top;
    }

    return {x: xPos, y: yPos};
}