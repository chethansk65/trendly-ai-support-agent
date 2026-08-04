function Message({ sender, text }) {
  return (
    <div
      style={{
        display: "flex",
        justifyContent: sender === "user" ? "flex-end" : "flex-start",
        marginBottom: "12px",
      }}
    >
      <div
        style={{
          backgroundColor: sender === "user" ? "#2563eb" : "#e5e7eb",
          color: sender === "user" ? "#fff" : "#000",
          padding: "10px 14px",
          borderRadius: "12px",
          maxWidth: "70%",
          whiteSpace: "pre-wrap",
        }}
      >
        {text}
      </div>
    </div>
  );
}

export default Message;