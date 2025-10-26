from fastapi import Form
from pydantic import BaseModel
from typing import List, Optional


class Item(BaseModel):
    item: str
    status: str


class Todo(BaseModel):
    id: Optional[int] = None
    item: str

    @classmethod
    def as_form(cls, item: str = Form(...)):
        return cls(item=item)

    class Config:
        json_schema_extra = {"Example": {"id": 1, "item": "Example schema !"}}


class TodoItem(BaseModel):
    item: str

    class Config:
        json_schema_extra = {"Example": {"item": "Read the next chapter of the book"}}


class TodoItems(BaseModel):
    todos: List[TodoItem]

    class Config:
        json_schema_extra = {
            "Example": {
                "todos": [
                    {"item": "Example schema 1"},
                    {"item": "Example schema 2"},
                ]
            }
        }
