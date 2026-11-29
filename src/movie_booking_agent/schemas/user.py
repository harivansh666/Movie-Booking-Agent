from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class User(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^usr_\d{3}$")
    name: str = Field(min_length=1)
    email: str = Field(min_length=3)
    phone: str = Field(min_length=10)
