from pydantic import BaseModel, Field


class GeneratedJoke(BaseModel):
    topic: str = Field(description="The topic supplied by the user")
    title: str = Field(description="A short, playful title for the joke")
    setup: str = Field(description="The opening line that establishes the joke")
    punchline: str = Field(description="The humorous ending to the joke")
    style: str = Field(description="The kind of humor used, such as a pun or wordplay")
    rating: int = Field(ge=1, le=5, description="A lighthearted joke rating from 1 to 5")
