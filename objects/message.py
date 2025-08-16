from dataclasses import dataclass

from uuid import UUID
from typing import List

@dataclass
class Comment:
    userId: UUID
    name: str
    message: str
    location_data: tuple[float, float]

@dataclass
class Message:
    uuid: UUID
    message: str
    location_data: tuple[float, float]
    original_user: str
    users: List[Comment]
