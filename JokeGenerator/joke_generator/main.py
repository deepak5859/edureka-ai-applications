import argparse

from joke_generator.chain import build_joke_chain
from joke_generator.config import create_chat_model


def main() -> None:
    argument_parser = argparse.ArgumentParser(
        description="Generate a structured, family-friendly joke about a topic."
    )
    argument_parser.add_argument(
        "topic",
        nargs="?",
        help="Joke topic. If omitted, you will be prompted for one.",
    )
    args = argument_parser.parse_args()

    topic = (args.topic if args.topic is not None else input("Enter a joke topic: ")).strip()
    if not topic:
        argument_parser.error("topic must not be empty")

    joke = build_joke_chain(create_chat_model()).invoke({"topic": topic})
    print(f"\nTopic: {joke.topic}")
    print(f"Title: {joke.title}")
    print(f"Setup: {joke.setup}")
    print(f"Punchline: {joke.punchline}")
    print(f"Style: {joke.style}")
    print(f"Rating: {joke.rating}/5")


if __name__ == "__main__":
    main()
