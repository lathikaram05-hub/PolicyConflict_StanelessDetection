from pydantic import BaseModel


class VectorMetadata(BaseModel):

    id: str

    policy: str

    section: str

    text: str