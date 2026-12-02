from agent import LocalAgent


def main():
    agent = LocalAgent()
    print("MyLocalAgent is ready. Type 'help' for commands or 'quit' to exit.")

    while True:
        try:
            message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if message.lower() in {"quit", "exit"}:
            break
        if message:
            print(f"Agent: {agent.respond(message)}")


if __name__ == "__main__":
    main()
