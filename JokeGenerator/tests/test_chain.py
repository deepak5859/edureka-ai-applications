import json
import unittest

from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from joke_generator.chain import build_joke_chain
from joke_generator.schemas import GeneratedJoke


class JokeChainTests(unittest.TestCase):
    def test_lcel_chain_parses_model_response_into_validated_joke(self) -> None:
        model_response = {
            "topic": "space",
            "title": "A Stellar Career",
            "setup": "Why did the astronaut bring a pencil?",
            "punchline": "To draw a little space.",
            "style": "wordplay",
            "rating": 4,
        }
        def fake_model(prompt):
            self.assertIn("Topic: space", prompt.to_string())
            return AIMessage(content=json.dumps(model_response))

        model = RunnableLambda(fake_model)

        joke = build_joke_chain(model).invoke({"topic": "space"})

        self.assertIsInstance(joke, GeneratedJoke)
        self.assertEqual(joke.topic, "space")
        self.assertEqual(joke.punchline, "To draw a little space.")
        self.assertGreaterEqual(joke.rating, 1)
        self.assertLessEqual(joke.rating, 5)


if __name__ == "__main__":
    unittest.main()
