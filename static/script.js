document.getElementById("chat-form").addEventListener("submit", async function (e) {
  e.preventDefault();

  const input = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");
  const userMessage = input.value.trim();
  if (!userMessage) return;

  addMessage("user", userMessage);
  input.value = "";

  const loading = addMessage("ai", "Thinking...");
  
  try {
    const response = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `user_input=${encodeURIComponent(userMessage)}`
    });

    const data = await response.json();
    chatBox.removeChild(loading);
    addMessage("ai", data.response);
  } catch {
    chatBox.removeChild(loading);
    addMessage("ai", "⚠️ Something went wrong.");
  }

  chatBox.scrollTop = chatBox.scrollHeight;
});

function addMessage(sender, text) {
  const msg = document.createElement("div");
  msg.classList.add("message", sender);
  msg.textContent = text;
  document.getElementById("chat-box").appendChild(msg);
  return msg;
}
