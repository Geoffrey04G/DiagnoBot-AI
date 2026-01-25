export default function MessageBubble({ message }) {
  if (!message || !message.role || !message.content) return null;

  return (
    <div className={`bubble ${message.role}`}>
      {message.content}
    </div>
  );
}
