import { useState } from "react";
import { sendMessage } from "../services/api";
import MessageBubble from "./MessageBubble";
import EmergencyAlert from "./EmergencyAlert";

export default function ChatBox() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [emergency, setEmergency] = useState(false);

const handleSend = async () => {
  if (!input.trim()) return;

  const userMsg = {
    role: "user",
    content: input
  };

  setMessages(prev => [...prev, userMsg]);
  setInput("");

  try {
    const res = await sendMessage(input);

    const botMsg = {
      role: "assistant",
      content: res?.reply || "Sorry, I couldn't understand that."
    };

    setMessages(prev => [...prev, botMsg]);

  } catch (err) {
    setMessages(prev => [
      ...prev,
      {
        role: "assistant",
        content: "⚠️ Server error. Please try again later."
      }
    ]);
  }
};


  return (
    <div className="chat-container">
      {emergency && <EmergencyAlert />}

      <div className="messages">
        {messages.map((m, i) => (
          <MessageBubble key={i} message={m} />
        ))}
      </div>

      <div className="input-box">
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="Describe your symptoms..."
        />
        <button onClick={handleSend}>Send</button>
      </div>
    </div>
  );
}
