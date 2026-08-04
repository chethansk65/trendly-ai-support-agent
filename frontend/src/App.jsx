import ChatBox from "./components/ChatBox";
import "./App.css";

function App() {
  return (
    <div className="app">
      <h1>🛍️ Trendly AI Support Agent</h1>

      <p>
        Ask about your orders, returns, exchanges, or Trendly policy.
      </p>

      <ChatBox />
    </div>
  );
}

export default App;