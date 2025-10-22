document.addEventListener("DOMContentLoaded", () => {
  const chatBox = document.getElementById("chat-box");
  const userInput = document.getElementById("user-input");
  const sendBtn = document.getElementById("send-btn");

  async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    addMessage("user", message);
    userInput.value = "";

    const loading = addLoading();
    try {
      const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message })
      });
      const data = await response.json();

      removeLoading(loading);
      addMessage("bot", data.reply);
    } catch (err) {
      removeLoading(loading);
      addMessage("bot", "⚠️ Error: Unable to connect to the server.");
    }
  }

  function addMessage(sender, text) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender);
    messageDiv.textContent = text;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
  }

  function addLoading() {
    const loadingDiv = document.createElement("div");
    loadingDiv.classList.add("message", "bot", "loading");
    loadingDiv.innerHTML = "<span></span><span></span><span></span>";
    chatBox.appendChild(loadingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
    return loadingDiv;
  }

  function removeLoading(loadingDiv) {
    if (loadingDiv && chatBox.contains(loadingDiv)) {
      chatBox.removeChild(loadingDiv);
    }
  }

  sendBtn.addEventListener("click", sendMessage);
  userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
  });
});
