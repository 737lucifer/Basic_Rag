from hr_assistant.pipeline import ask_agent,build_hr_agent

def main():
    print("build hr assistanti")
    agent = build_hr_agent()
    print("agent is ready")

    demo_question=[
        "how leaves do i get",
        "can i take wfh everyday",
        "what is the notice period and porbation period"
    ]

    for q in demo_question:
        print("+"*60)
        print(q)
        print("+"*60)
        print(ask_agent(agent,q))


if __name__ == "__main__":
    main()