from app.agent.orchestrator import TrendlyAgent

agent = TrendlyAgent()

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    answer = agent.chat(question)

    print("\nTrendly:", answer)