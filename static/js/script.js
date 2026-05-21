document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("gitaAskForm");
    const questionInput = document.getElementById("gitaQuestion");
    const responseBox = document.getElementById("gitaResponse");
    const guidanceMessage = document.getElementById("guidanceMessage");
    const matchedVerses = document.getElementById("matchedVerses");

    if (!form) {
        return;
    }

    form.addEventListener("submit", async function (event) {

        event.preventDefault();
          console.log("Ask Krishna clicked");
        const userQuestion = questionInput.value.trim();
          console.log("User question:", userQuestion);
        if (!userQuestion) {
            return;
        }

        responseBox.style.display = "block";
        guidanceMessage.innerText = "Searching Bhagavad Gita wisdom...";
        matchedVerses.innerHTML = "";

        try {

            const response = await fetch("/ask-gita", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    problem: userQuestion
                })
            });
            console.log("Fetch response:", response);
            const data = await response.json();

            console.log(data);
            console.log("API response data:", data);
            
            if (!data.success) {
                guidanceMessage.innerText = data.error || "Something went wrong.";
                return;
            }

            guidanceMessage.innerText = data.message;

            if (!data.verses || data.verses.length === 0) {
                matchedVerses.innerHTML = "<p>No related verses found.</p>";
                return;
            }

            data.verses.forEach(function (verse) {

                const verseCard = document.createElement("div");
                verseCard.className = "verse-card";

                verseCard.innerHTML = `
                    <h3>Chapter ${verse.chapter}, Verse ${verse.verse_number}</h3>

                    <p class="sanskrit">${verse.slok || ""}</p>

                    <p class="transliteration">${verse.transliteration || ""}</p>

                    <h4>Hindi Meaning</h4>
                    <p>${verse.hindi || "Hindi meaning not available."}</p>

                    <h4>English Meaning</h4>
                    <p>${verse.english || "English meaning not available."}</p>
                `;

                matchedVerses.appendChild(verseCard);
            });

            questionInput.value = userQuestion;

        } catch (error) {

            console.error(error);

            guidanceMessage.innerText = "Unable to get guidance. Please try again.";

        }

    });

});
