import { useState } from "react";
import Sidebar from "../components/Sidebar";
import ChatBox from "../components/ChatBox";
import Header from "../components/Header";

export default function ChatPage() {
  const [sessionId, setSessionId] = useState(null);

  return (
    <div className="app-container">
      <Sidebar setSessionId={setSessionId} />
      <div className="main-panel">
        <Header />
        <ChatBox sessionId={sessionId} setSessionId={setSessionId} />
      </div>
    </div>
  );
}
