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

    return await response.json();
}