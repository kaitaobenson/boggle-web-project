// Show connections on the board visually

let lines = []; // list of line html elements

export function updateConnections(path) {
    const lineCount = path.length - 1;

    removeLinesToLength(lineCount);

    for (i = 0; i < lineCount; i++) {
        const tile1 = getTileCenter(path[i]);
        const tile2 = getTileCenter(path[i + 1]);

        const lineData = new LineData(
            tile1.x, tile1.y, tile2.x, tile2.y
        );

        if (i >= lines.length) {
            addLine(lineData);
        } else {
            updateLine(i, lineData);
        }
    }

}

class LineData {
    constructor(x1, y1, x2, y2) {
        this.x1 = x1;
        this.y1 = y1;
        this.x2 = x2;
        this.y2 = y2;
    }
}

function addLine(lineData) {
    const newLine = document.createElement("div");

    newLine.className = "line";
    newLine.id = `line-${lines.length}`;
    lines.push(newLine);
   
    document.querySelector(".line_container").appendChild(newLine);
    updateLine(lines.length - 1, lineData);
}

function removeLinesToLength(len) {
    while (lines.length > len) {
        const line = lines.pop();
        line.remove();
    }
}

function updateLine(id, lineData) {
    const line = lines[id];
   
    let distance = Math.sqrt(
        (lineData.x2 - lineData.x1) ** 2 +
        (lineData.y2 - lineData.y1) ** 2
    );
   
    let angle = Math.atan2(
        (lineData.y2 - lineData.y1), (lineData.x2 - lineData.x1)
    );
   
    line.style.setProperty("transform", `rotate(${angle}rad)`);
    line.style.setProperty("transform-origin", `top ${x1}px left ${y1}px`);
    line.style.setProperty("length", `${distance}px`);
}