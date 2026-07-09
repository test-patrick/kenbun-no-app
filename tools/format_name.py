from pydantic import BaseModel

class Name(BaseModel):
    value: str

def format_name(value: str) -> str:
    return Name(value=value).value.title()
