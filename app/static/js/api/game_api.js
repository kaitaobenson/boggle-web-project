// TODO: Not connected to backend btw (These pathes don't exist yet)

// --- Swap Phase methods ---

// Swap a tile on the board
export async function makeSwap(boardX, boardY, swapIndex) {
    
    const response = await fetch("/make-swap", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            board_x: boardX,
            board_y: boardY, 
            swap_index: swapIndex,
            game_session_id: GAME_SESSION_ID 
        })
    });

    if (!response.ok) {
        throw new Error("Swap failed");
    }
    
    return response.json();
}


// --- Word Phase methods ---

// Highlight the path as the user types
export async function checkWord(word) {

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

    if (!response.ok) {
        throw new Error("Word check failed");
    }

    return response.json();
}

// Submit a word and check if it's valid
export async function submitWord(word) {

    const response = await fetch("/submit-word", {
        method: "POST",
        
        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            word: word,
            game_session_id: GAME_SESSION_ID
        })
    });

    if (!response.ok) {
        throw new Error("Word submission failed");
    }

    return response.json();
}