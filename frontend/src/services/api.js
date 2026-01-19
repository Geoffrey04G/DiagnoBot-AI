export async function sendMessage(text, sessionId) {
  const response = await fetch("http://127.0.0.1:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      session_id: sessionId,
      language: "en",
      symptoms: text.split(",")
    })
  });

  return await response.json();
}
