import React from "react";

export default function MessageBubble({ message }) {
  return (
    <div className={`bubble ${message.role}`}>
      <p>{message.text}</p>

      {message.conditions && (
        <div className="conditions">
          {Object.entries(message.conditions).map(([category, items]) => (
            <div key={category}>
              <strong>{category}</strong>
              <ul>
                {items.map((c, i) => (
                  <li key={i}>{c}</li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
