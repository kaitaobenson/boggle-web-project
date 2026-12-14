// Show word connections on the board visually

import { getTileCenterPosition } from "./board";

const lineContainer = document.getElementById("line-container");
let lines = []; // list of line html elements

// --- Public functions ---

export function renderPath(path) {
    updateHighlightsForPath(path);
    updateLinesForPath(path);
}

export function clearPath() {
    clearHighlights();
    clearLines();
}


// --- Tile highlights ---

function updateHighlights(path) {
    for (const [x, y] of path) {
        const tile = document.querySelector(
            `.game-tile[data-x="${x}"][data-y="${y}"]`
        )
        
        if (tile) {
            tile.classList.add("highlighted");
        }
    }
}

function clearHighlights() {
    document.querySelectorAll(".highlighted")
    .forEach(tile => tile.classList.remove("highlighted"));
}


// --- Line management ---

function updateConnections(path) {
    const lineCount = path.length - 1;

    resizeLines(lineCount);

    for (let i = 0; i < lineCount; i++) {
        const start = getPosition(path[i]);
        const end = getPosition(path[i + 1]);

        updateLine(lines[i], start, end);
    }
}

function getPosition([x, y]) {
    return getTileCenterPosition(x, y, lineContainer);
}

function resizeLines(len) {
    while (lines.length < len) {
        const line = createLine();
        lines.push(line);
        lineContainer.appendChild(line)
    }

    while (lines.length > len) {
        const line = lines.pop();
        line.remove();
    }
}

function clearConnections() {
    resizeLines(0);
}

// --- Individual line rendering ---

function createLine() {
    const newLine = document.createElement("div");
    newLine.className = "line";

    return newLine;
}

function updateLine(line, start, end) {
    const dx = end.x - start.x;
    const dy = end.y - start.y;

    const distance = Math.sqrt(dx ** 2 + dy ** 2);
   
    const angle = Math.atan2(dy, dx);
   
    line.style.width = `${distance}px`;
    line.style.left = `${lineData.x1}px`;
    line.style.top = `${lineData.y1}px`;
    line.style.transform = `rotate(${angle}rad)`;    
}