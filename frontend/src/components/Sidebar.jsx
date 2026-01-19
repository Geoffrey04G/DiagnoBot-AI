import React, { useState } from "react";

export default function Sidebar({ setSessionId }) {
  const [sessions, setSessions] = useState([]);

  function newChat() {
    setSessionId(null);
  }

  return (
    <div className="sidebar">
      <button className="new-chat" onClick={newChat}>
        + New Chat
      </button>

      <div className="session-list">
        {sessions.length === 0 && (
          <p className="empty">No previous chats</p>
        )}
      </div>
    </div>
  );
}
