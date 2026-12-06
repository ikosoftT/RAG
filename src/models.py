"""represent our data models from DataModeling archetucter."""
from pydantic import BaseModel, Field, model_validator
from typing import List
from uuid import uuid4


class MinimalSource(BaseModel):
    """minimal representation of data source"""
    file_path: str = Field(min_length=1)
    first_character_index: int = Field(ge=0)
    last_character_index: int = Field(ge=0)

    @model_validator(mode="after")
    def validate_indices(self) -> "MinimalSource":
        if self.last_character_index <= self.first_character_index:
            raise ValueError("MinimalSource: Invalid char range.")
        return self


class Document(BaseModel):
    """Represent a document file"""
    file_path: str = Field(min_length=1)
    content: str = Field(min_length=1)


class Chunk(MinimalSource):
    """extrected segment from a doc"""
    content: str = Field(min_length=1, max_length=2000)

    @model_validator(mode="after")
    def validate_chunk(self) -> "Chunk":
        if len(self.content) != (
            self.last_character_index - self.first_character_index
        ):
            raise ValueError(
                "Chunk Validation Error: content len != char index!")
        return self
# EXTERNAL MODELS


class UnansweredQuestion(BaseModel):
    question_id: str = Field(default_factory=lambda: str(uuid4()))
    question: str


class AnsweredQuestion(UnansweredQuestion):
    sources: List[MinimalSource]
    answer: str


class RagDataset(BaseModel):
    rag_questions: List[AnsweredQuestion | UnansweredQuestion]


class MinimalSearchResults(BaseModel):
    question_id: str
    question: str
    retrieved_sources: List[MinimalSource]


class MinimalAnswer(MinimalSearchResults):
    answer: str


class StudentSearchResults(BaseModel):
    search_results: List[MinimalSearchResults]
    k: int = Field(ge=0)


class StudentSearchResultsAndAnswer(BaseModel):
    search_results: List[MinimalAnswer]
    k: int = Field(ge=0)
