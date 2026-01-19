import React, { useState } from "react";
import MessageBubble from "./MessageBubble";
import EmergencyAlert from "./EmergencyAlert";
import { sendMessage } from "../services/api";

export default function ChatBox({ sessionId, setSessionId }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [emergency, setEmergency] = useState(false);

  async function handleSend() {
    if (!input.trim()) return;

    const userMessage = {
      role: "user",
      text: input
    };

    setMessages(prev => [...prev, userMessage]);
    setInput("");

    const response = await sendMessage(input, sessionId);

    if (!sessionId) {
      setSessionId(response.session_id);
    }

    if (response.emergency) {
      setEmergency(true);
    }

    const aiMessage = {
      role: "ai",
      text: response.advice,
      conditions: response.possible_conditions
    };

    setMessages(prev => [...prev, aiMessage]);
  }

  return (
    <div className="chat-box">
      {emergency && <EmergencyAlert />}

      <div className="messages">
        {messages.map((msg, index) => (
          <MessageBubble key={index} message={msg} />
        ))}
      </div>

      <div className="input-area">
        <input
          placeholder="Describe your symptoms..."
          value={input}
          onChange={e => setInput(e.target.value)}
        />
        <button onClick={handleSend}>Send</button>
      </div>
    </div>
  );
}
