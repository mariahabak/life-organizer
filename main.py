from orchestrator import Orchestrator


def main():
    print("=== Multi-Agent Life Organizer (simple CLI) ===")
    print("Commands examples:")
    print("  add task finish math homework")
    print("  list tasks")
    print("  plan my day")
    print("  Or just ask: How can I focus better?\n")
    print("Type 'exit' to quit.\n")

    orch = Orchestrator()

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        response = orch.handle_user_message(user_input)
        rtype = response.get("type")

        if rtype == "task_added":
            print(f"→ {response['message']}")
        elif rtype == "tasks_list":
            tasks = response["tasks"]
            if not tasks:
                print("→ No tasks yet.")
            else:
                print("→ Your tasks:")
                for t in tasks:
                    print(f"  [{t['id']}] {t['title']} (status: {t['status']})")
        elif rtype == "plan":
            print("→ Here is your plan:")
            print(response["plan"])
        elif rtype == "advice":
            print("→ Advice:")
            print(response["advice"])
        else:
            print("→ Raw response:", response)


if __name__ == "__main__":
    main()
