#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   space_station.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/01 13:24:26 by danicamp            #+#    #+#            #
#   Updated: 2026/08/03 18:32:56 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class Space_station(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field()
    is_operational: bool = Field(default=True)
    notes: str = Field(max_length=200, default="")


if __name__ == "__main__":
    space = Space_station(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance="2025-10-12T14:30:00",  # type: ignore
        is_operational=True,
    )
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    print(f"ID: {space.station_id}")
    print(f"Name: {space.name}")
    print(f"Crew: {space.crew_size} people")
    print(f"Power: {space.power_level}%")
    print(f"Oxygen: {space.oxygen_level}%")
    if space.is_operational:
        print("Status: Operational")
    else:
        print("Status: Not operational")
    print("\n========================================")
    print("Expected validation error:")
    try:
        space2 = Space_station(
                station_id="ISS001",
                name="International Space Station",
                crew_size=23,
                power_level=85.5,
                oxygen_level=92.3,
                last_maintenance="2025-10-12T14:30:00",  # type: ignore
                is_operational=True,
            )
    except ValidationError as e:
        print(f"{e.errors()[0]['msg']}")
