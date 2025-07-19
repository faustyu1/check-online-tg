from dataclasses import dataclass

@dataclass
class Message:
    unique_id: str
    author_id: int
    created_at: str

@dataclass
class CheckIn:
    message_unique_id: str
    user_id: int
    full_name: str
    checkin_date: str 