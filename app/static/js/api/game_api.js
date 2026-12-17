// All API functions for interacting with backend routes 

import { GAME_SESSION_ID } from "../game.js";

// --- Swap Phase methods ---

// Swap a tile on the board
export async function makeSwap(x, y, poolIndex) {
    
    const response = await fetch("/make-swap", {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },
        
        body: JSON.stringify({
            x: x,
            y: y, 
            pool_index: poolIndex,
            game_session_id: GAME_SESSION_ID 
        })
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Swap failed");
    }
    
    return data;
}


// --- Word Phase methods ---

// Check the path on the board as the user types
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

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Word check failed");
    }

    return data;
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

    const data = await response.json()

    if (!response.ok) {
        throw new Error(data.error || "Word submission failed");
    }

    return data;
}