from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

from joke_generator.schemas import GeneratedJoke


_parser = PydanticOutputParser(pydantic_object=GeneratedJoke)
_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Write one concise, family-friendly joke about the supplied topic. "
            "Return only the requested structured data.\n{format_instructions}",
        ),
        ("human", "Topic: {topic}"),
    ]
).partial(format_instructions=_parser.get_format_instructions())


def build_joke_chain(model: Runnable) -> Runnable:
    return _prompt | model | _parser
