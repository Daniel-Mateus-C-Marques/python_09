#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   space_crew.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/08/03 16:19:39 by danicamp            #+#    #+#            #
#   Updated: 2026/08/03 18:35:45 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, model_validator, ValidationError


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_validator(self):
        if list(self.mission_id)[0] != "M":
            raise ValueError("Mission ID must start with 'M'")
        for member in self.crew:
            is_in = False
            if member.rank == (Rank.COMMANDER or Rank.CAPTAIN):
                is_in = True
                break
        if not is_in:
            raise ValueError("Must have at least one Commander or Captain")
        if self.duration_days > 365:
            xp = 0
            for member in self.crew:
                if member.years_experience >= 5:
                    xp += 1
            if xp < len(self.crew) / 2:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")
        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")
        return self


if __name__ == "__main__":
    try:
        sarah = CrewMember(
            member_id="m144",
            name="Sarah Connor",
            rank=Rank.COMMANDER,
            age=40,
            specialization="Mission Command",
            years_experience=20
        )
        john = CrewMember(
                member_id="m135",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=40,
                specialization="Navigation",
                years_experience=20
            )
        alice = CrewMember(
                member_id="m155",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=40,
                specialization="Engineering",
                years_experience=20
            )
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2025-10-30T18:00:00",  # type: ignore
            duration_days=900,
            crew=[sarah, john, alice],
            budget_millions=2500,
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"{error['msg']}")
    print("Space Mission Crew Validation")
    print("=========================================")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(f"  - {member.name} ({member.rank.value}) - "
              "{member.specialization}")
    print("\n=========================================")
    print("Expected validation error:")
    try:
        sarah2 = CrewMember(
            member_id="m144",
            name="Sarah Connor",
            rank=Rank.OFFICER,
            age=40,
            specialization="Mission Command",
            years_experience=20
        )
        john2 = CrewMember(
                member_id="m135",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=40,
                specialization="Navigation",
                years_experience=20
            )
        alice2 = CrewMember(
                member_id="m155",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=40,
                specialization="Engineering",
                years_experience=20
            )
        mission2 = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2025-10-30T18:00:00",  # type: ignore
            duration_days=900,
            crew=[sarah2, john2, alice2],
            budget_millions=2500,
        )
    except ValidationError as e:
        for error in e.errors():
            print(f"{error['msg']}")
