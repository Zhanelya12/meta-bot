async function send() {
    const input = document.getElementById("question");
    const chat = document.getElementById("chat");

    const question = input.value;
    if (!question) return;

    // USER message
    chat.innerHTML += `<div class="msg user">👨‍🎓 ${question}</div>`;
    input.value = "";

    // loading message
    const loadingId = Date.now();
    chat.innerHTML += `<div class="msg bot" id="${loadingId}">🤖 Думаю...</div>`;

    chat.scrollTop = chat.scrollHeight;

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        document.getElementById(loadingId).innerHTML = `🤖 ${data.answer}`;

        chat.scrollTop = chat.scrollHeight;

    } catch (error) {
        document.getElementById(loadingId).innerHTML = "❌ Ошибка сервера";
    }
}
function clearChat() {
    document.getElementById("chat").innerHTML = "";
}

function quick(text) {
    document.getElementById("question").value = text;
    send();
}

document.getElementById("question").addEventListener("keypress", function(e) {
    if (e.key === "Enter") {
        send();
    }
});