#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   alien_contact.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/02 13:42:09 by danicamp            #+#    #+#            #
#   Updated: 2026/08/02 14:51:11 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from enum import Enum
from pydantic import (
                      BaseModel,
                      Field,
                      PastDatetime,
                      model_validator,
                      ValidationError
                     )


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15, pattern=r"^AC")
    timestamp: PastDatetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def contact_validator(self):
        if (
            self.contact_type == ContactType.physical
            and not self.witness_count
           ):
            raise ValueError("Physical contact requires"
                             " at least 1 witness")
        if (
            self.contact_type == ContactType.telepathic and
            self.witness_count < 3
           ):
            raise ValueError("Telepathic contact requires"
                             " at least 3 witness")
        if (
            self.signal_strength > 7 and not self.message_received
        ):
            raise ValueError("Strong signals (> 7.0) should "
                             "include received messages")
        return self


if __name__ == "__main__":
    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.radio,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received='Greetings from Zeta Reticuli',
            timestamp="2025-10-27T12:00:00"  # type: ignore
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"{error}")

    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.location}")
    print(f"witnesses: {contact.witness_count}")
    print(f"Message: {contact.message_received}")
    print("\n======================================")
    print("Expected validation error:")
    try:
        contact2 = AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.telepathic,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received='Greetings from Zeta Reticuli',
            timestamp="2025-10-27T12:00:00"  # type: ignore
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"{error['msg']}")
