from pydantic import Field, BaseModel, model_validator, ValidationError
from datetime import datetime
from typing import Optional
from enum import Enum


class ContactType(Enum):
    RADIO = 1,
    VISUAL = 2,
    PHYSICAL = 3,
    TELEPATHIC = 4,


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(max_length=100, min_length=3)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500)
    is_verified: bool = Field(False)

    @model_validator(mode='after')
    def validator(self) -> "AlienContact":
        if not self.contact_id.startswith('AC'):
            raise ValueError('Contact ID must start with "AC" (Alien Contact)')
        if (self.contact_type == ContactType.PHYSICAL and not
            self.is_verified):
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC and
            self.witness_count < 3):
            raise ValueError("Telepathic conctact requires at least 3 "
                             "witness")
        if (self.signal_strength > 7.0 and not self.message_received):
            raise ValueError("Strong signals (> 7.0) should "
                             "include received messages")
        return self

    def show(self):
        print("Valid contact report:")
        print(f"ID: {self.contact_id}")
        print(f"Type: {self.contact_type}")
        print(f"Location: {self.location}")
        print(f"Signal: {self.signal_strength}/10")
        print(f"Duration: {self.duration_minutes} minutes")
        print(f"Witnesses: {self.witness_count}")
        print(f"Message: {self.message_received}")


def main() -> None:
    print("Alien Contact Log Validation")
    print("========================================")

    try:
        alien_contact = AlienContact(contact_id="AC_2024_001",
                                     timestamp=datetime(2026, 11, 18, 1, 21),
                                     location="Area 51, Nevada",
                                     contact_type=ContactType.RADIO,
                                     signal_strength=8.5,
                                     duration_minutes=45,
                                     witness_count=5,
                                     message_received="Greetings from "
                                     "Zeta Reticuli",
                                     )
        alien_contact.show()
    except ValidationError as e:
        print(e.errors()[0]["msg"])

    print("\n========================================")
    print("Excpected validation error:")
    try:
        alien_contact = AlienContact(contact_id="AC_2024_001",
                                     timestamp=datetime(2026, 11, 18, 1, 21),
                                     location="Area 51, Nevada",
                                     contact_type=ContactType.TELEPATHIC,
                                     signal_strength=8.5,
                                     duration_minutes=45,
                                     witness_count=2,
                                     message_received="Greetings from "
                                     "Zeta Reticuli",
                                     )
    except ValidationError as e:
        print(e.errors()[0]["msg"][13:])


if __name__ == "__main__":
    main()
