document.querySelectorAll(".auto-save").forEach(field => {

    let originalValue = field.value;

    field.addEventListener("blur", async () => {

        if (field.value === originalValue) {
            return;
        }

        const response = await fetch("/update-deck", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                deck_id: field.dataset.deckId,
                field: field.dataset.field,
                value: field.value
            })
        });

        if (response.ok) {
            originalValue = field.value;
            console.log("Saved!");
        } else {
            const error = await response.json();
            console.log("Status:", response.status);
            console.log("Error:", error);
            alert("Failed to save changes.");
        }
    });

});