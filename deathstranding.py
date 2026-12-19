from __future__ import annotations

import functools, random
from typing import List, Dict, Set

from dataclasses import dataclass

from Options import Toggle, Option, DefaultOnToggle, TextChoice, NamedRange

from ..game import Game
from ..game_objective_template import GameObjectiveTemplate

from ..enums import KeymastersKeepGamePlatforms

@dataclass
class DeathStrandingArchipelagoOptions:
    deathstranding_directors_cut: DeathStrandingDirectorsCut


class DeathStrandingGame(Game):
    name = "Death Stranding"
    platform = KeymastersKeepGamePlatforms.PS4

    platforms_other = [
        KeymastersKeepGamePlatforms.XSX,
        KeymastersKeepGamePlatforms.PC,
        KeymastersKeepGamePlatforms.PS5, 
    ]

    is_adult_only_or_unrated = True

    options_cls = DeathStrandingArchipelagoOptions

    # Constraints
    def optional_game_constraint_templates(self) -> list[GameObjectiveTemplate]:
       
        return []

    
    def game_objective_templates(self) -> List[GameObjectiveTemplate]:
        game_objective_templates: List[GameObjectiveTemplate] = list()

        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Complete a delivery to DESTINATION",
                data={
                    "DESTINATION": (self.delivery_targets, 1),
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=10,
            ),
            GameObjectiveTemplate(
                label="Replay the Nightmare NIGHTMARE",
                data={
                    "NIGHTMARE": (self.war_nightmares, 1),
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=3,
            ),
            GameObjectiveTemplate(
                label="Build CONSTRUCTION",
                data={
                    "CONSTRUCTION": (self.constructions, 1),
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Build and fully upgrade CONSTRUCTION",
                data={
                    "CONSTRUCTION": (self.constructions, 1),
                },
                is_time_consuming=False,
                is_difficult=True,
                weight=4,
            ),                                    
            GameObjectiveTemplate(
                label="Build or repair a Highway section", 
                data={
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=3,
            ),
        ])

        if self.include_dc:
            game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Build CONSTRUCTION",
                data={
                    "CONSTRUCTION": (self.constructions_dc, 1),
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Build and fully upgrade CONSTRUCTION",
                data={
                    "CONSTRUCTION": (self.constructions_dc, 1),
                },
                is_time_consuming=False,
                is_difficult=True,
                weight=4,
            ),       
            GameObjectiveTemplate(
                label="Replay the NIGHTMARE",
                data={
                    "NIGHTMARE": (self.bt_nightmares, 1),
                },
                is_time_consuming=False,
                is_difficult=True,
                weight=4,
            ),       

            ])


        return game_objective_templates
            
    # Property checks
    @property
    def include_dc(self) -> bool:
        return self.archipelago_options.deathstranding_directors_cut.value

    # Data lists
    @staticmethod
    def delivery_targets() -> List[str]:
        return [
            "Central Knot City", "Capital Knot City", "Waystation West of Capital Knot City", "Distribution Center West of Capital Knot City", "Ludens Fan", "Wind Farm", "Musician", "Port Knot City", "Lake Knot City", "Engineer", "Elder", "Craftsman", "Distribution Center South of Lake Knot City", "collector", "Weather Station", "Timefall Farm", "Junk Dealer", "Chiral Artist's Studio", "South Knot City", "Waystation North of Mountain Knot City", "Distribution Center North of Mountain Knot City", "Mountain Knot City", "Roboticist", "Doctor", "Mountaineer", "Photographer", "Novelist's Son", "Spiritualist", "First Prepper", "Heartman's Lab", "Geologist", "Paleontologist", "Evo-Devo Biologist", "Veteran Porter"
        ]

    @staticmethod
    def constructions() -> List[str]:
        return [
            "Postbox", "Generator", "Watchtower", "Timefall Shelter", "Zip-line", "Bridge", "Safehouse"
        ]

    @staticmethod
    def war_nightmares() -> List[str]:
        return [
            "World War 1", "World War 2", "Vietname War"
        ]


    @staticmethod
    def bt_nightmares() -> List[str]:
        return [
            "Port Knot City BT Battle", "Second Nightmare Battle", "Third Nightmare Battle", "Fourth Nightmare Battle", "Higgs Battle"
       ]
 
    @staticmethod
    def constructions_dc() -> List[str]:
        return [
            "Cargo Catapult", "Jump Ramp", "Chiral Bridge"
        ]




# Archipelago Options 
class DeathStrandingDirectorsCut(DefaultOnToggle):
    """Include Directors Cut Expansion"""
    display_name = "Include Directors Cut Content"
