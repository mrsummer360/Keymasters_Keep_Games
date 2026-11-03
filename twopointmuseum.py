from __future__ import annotations

import functools, random
from typing import List, Dict, Set

from dataclasses import dataclass

from Options import Toggle, Option, DefaultOnToggle, TextChoice, NamedRange

from ..game import Game
from ..game_objective_template import GameObjectiveTemplate

from ..enums import KeymastersKeepGamePlatforms

@dataclass
class TwoPointMuseumArchipelagoOptions:
    # Modes
    tpm_include_challenges: TpmIncludeChallenges
    tpm_challenge_sandbox: TpmChallengeSandbox

    # Constraints
    tpm_loan_constraints: TpmLoanConstraints    

    # DLC
    tpm_include_explorer: TpmIncludeExplorer
    tpm_include_zooseum: TpmIncludeZooseum
    tpm_include_fantasy: TpmIncludeFantasy
    tpm_include_artyfacts: TpmIncludeArtyfacts
    tpm_include_rides_and_relics: TpmIncludeRidesAndRelics

    #Digiverse
    tpm_include_digiverse: TpmIncludeDigiverse

    #Max Levels
    tpm_max_curator_level: TpmMaxCuratorLevel
    tpm_max_museum_level: TpmMaxMuseumLevel
    tpm_max_stars: TpmMaxStars


class TwoPointMuseumGame(Game):
    name = "Two Point Museum"
    platform = KeymastersKeepGamePlatforms.PC

    platforms_other = [
        KeymastersKeepGamePlatforms.PS4,
        KeymastersKeepGamePlatforms.PS5,
        KeymastersKeepGamePlatforms.SW,
        KeymastersKeepGamePlatforms.XONE,
        KeymastersKeepGamePlatforms.XSX,
    ]

    is_adult_only_or_unrated = False

    options_cls = TwoPointMuseumArchipelagoOptions

    # Constraints
    def optional_game_constraint_templates(self) -> list[GameObjectiveTemplate]:
        tpm_constraint_list: list[GameObjectiveTemplate]

        tpm_constraint_list = []

        if self.include_loan_constraints:
                tpm_constraint_list.extend([
                GameObjectiveTemplate(    
                    label="Play in Sandbox Mode on Creative Difficulty CONSTRAINT",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1)
                    }, 
                    weight=4
                ),
                GameObjectiveTemplate(
                    label="Play in Sandbox Mode on Career Difficulty CONSTRAINT",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1)
                    },
                    weight=4
                ),
                GameObjectiveTemplate(    
                    label="Play in Sandbox Mode on Hardcore Difficulty CONSTRAINT",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1)
                    },
                    weight=4
                ),
                GameObjectiveTemplate(    
                    label="Custom HC Sandbox CONSTRAINT: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1),
                        "GOAL": (self.sandbox_goal, 1),
                        "THIEVES": (self.thief_threat, 1),
                        "LOTS": (self.lot_status, 1),
                        "CASH": (self.starting_cash_formatted, 1),
                        "KUDOSH": (self.starting_kudosh, 1),
                        "DONATIONS": (self.donation_multiplier, 1),
                        "SALARIES": (self.salary_multiplier, 1),
                        "MIN_GRANT": (self.minimum_monthly_grant, 1),
                        "MAX_GRANT": (self.maximum_monthly_grant, 1),
                        "CURATOR": (self.disable_curator_objectives, 1),
                        "UNLOCK_K": (self.unlock_kudosh_items, 1),
                        "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                        "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                        "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),
                        "UNLOCK_POI": (self.unlock_all_pois, 1),
                        "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                    },
                    weight=1
                ),
                GameObjectiveTemplate(    
                    label="Custom Creative Sandbox CONSTRAINT: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1),
                        "GOAL": (self.sandbox_goal, 1),
                        "THIEVES": (self.thief_threat, 1),
                        "LOTS": (self.lot_status, 1),
                        "CASH": (self.starting_cash_creative_formatted, 1),
                        "KUDOSH": (self.starting_kudosh_creative, 1),
                        "DONATIONS": (self.donation_multiplier, 1),
                        "SALARIES": (self.salary_multiplier, 1),
                        "MIN_GRANT": (self.minimum_monthly_grant, 1),
                        "MAX_GRANT": (self.maximum_monthly_grant, 1),
                        "CURATOR": (self.disable_curator_objectives, 1),
                        "UNLOCK_K": (self.unlock_kudosh_items, 1),
                        "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                        "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                        "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),
                        "UNLOCK_POI": (self.unlock_all_pois, 1),
                        "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                    },
                    weight=1
                ),
                GameObjectiveTemplate(    
                    label="Custom Career Sandbox CONSTRAINT: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                    data={
                        "CONSTRAINT": (self.loan_constraints, 1),
                        "GOAL": (self.sandbox_goal, 1),
                        "THIEVES": (self.thief_threat, 1),
                        "LOTS": (self.lot_status, 1),
                        "CASH": (self.starting_cash_career_formatted, 1),
                        "KUDOSH": (self.starting_kudosh_career, 1),
                        "DONATIONS": (self.donation_multiplier, 1),
                        "SALARIES": (self.salary_multiplier, 1),
                        "MIN_GRANT": (self.minimum_monthly_grant, 1),
                        "MAX_GRANT": (self.maximum_monthly_grant, 1),
                        "CURATOR": (self.disable_curator_objectives, 1),
                        "UNLOCK_K": (self.unlock_kudosh_items, 1),
                        "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                        "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                        "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),
                        "UNLOCK_POI": (self.unlock_all_pois, 1),
                        "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                    },
                    weight=1
                ),            
            ])        
            

        tpm_constraint_list.extend([
            GameObjectiveTemplate(    
                label="Play in Sandbox Mode on Creative Difficulty",
                data={}, 
                weight=4
            ),
            GameObjectiveTemplate(
                label="Play in Sandbox Mode on Career Difficulty",
                data={},
                weight=4
            ),
            GameObjectiveTemplate(    
                label="Play in Sandbox Mode on Hardcore Difficulty",
                data={},
                weight=4
            ),
            GameObjectiveTemplate(    
                label="Custom HC Sandbox: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                data={
                    "GOAL": (self.sandbox_goal, 1),
                    "THIEVES": (self.thief_threat, 1),
                    "LOTS": (self.lot_status, 1),
                    "CASH": (self.starting_cash_formatted, 1),
                    "KUDOSH": (self.starting_kudosh, 1),
                    "DONATIONS": (self.donation_multiplier, 1),
                    "SALARIES": (self.salary_multiplier, 1),
                    "MIN_GRANT": (self.minimum_monthly_grant, 1),
                    "MAX_GRANT": (self.maximum_monthly_grant, 1),
                    "CURATOR": (self.disable_curator_objectives, 1),
                    "UNLOCK_K": (self.unlock_kudosh_items, 1),
                    "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                    "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                    "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),                    
                    "UNLOCK_POI": (self.unlock_all_pois, 1),
                    "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                },
                weight=1
            ),
            GameObjectiveTemplate(    
                label="Custom Creative Sandbox: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                data={
                    "GOAL": (self.sandbox_goal, 1),
                    "THIEVES": (self.thief_threat, 1),
                    "LOTS": (self.lot_status, 1),
                    "CASH": (self.starting_cash_creative_formatted, 1),
                    "KUDOSH": (self.starting_kudosh_creative, 1),
                    "DONATIONS": (self.donation_multiplier, 1),
                    "SALARIES": (self.salary_multiplier, 1),
                    "MIN_GRANT": (self.minimum_monthly_grant, 1),
                    "MAX_GRANT": (self.maximum_monthly_grant, 1),
                    "CURATOR": (self.disable_curator_objectives, 1),
                    "UNLOCK_K": (self.unlock_kudosh_items, 1),
                    "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                    "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                    "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),                    
                    "UNLOCK_POI": (self.unlock_all_pois, 1),
                    "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                },
                weight=1
            ),
            GameObjectiveTemplate(    
                label="Custom Career Sandbox: GOAL, THIEVES, LOTS, CASH $, KUDOSH K, DONATIONS %, SALARIES %, MIN_GRANT $, MAX_GRANT $, CURATOR, UNLOCK_K, UNLOCK_ENLIGHTENMENT, UNLOCK_WORKSHOP, UNLOCK_FUNFAIR, UNLOCK_POI, SURVEY_LEVEL",
                data={
                    "GOAL": (self.sandbox_goal, 1),
                    "THIEVES": (self.thief_threat, 1),
                    "LOTS": (self.lot_status, 1),
                    "CASH": (self.starting_cash_career_formatted, 1),
                    "KUDOSH": (self.starting_kudosh_career, 1),
                    "DONATIONS": (self.donation_multiplier, 1),
                    "SALARIES": (self.salary_multiplier, 1),
                    "MIN_GRANT": (self.minimum_monthly_grant, 1),
                    "MAX_GRANT": (self.maximum_monthly_grant, 1),
                    "CURATOR": (self.disable_curator_objectives, 1),
                    "UNLOCK_K": (self.unlock_kudosh_items, 1),
                    "UNLOCK_ENLIGHTENMENT": (self.unlock_enlightenment_items, 1),
                    "UNLOCK_WORKSHOP": (self.unlock_workshop_contraptions, 1),
                    "UNLOCK_FUNFAIR": (self.unlock_funfair_blueprints, 1),
                    "UNLOCK_POI": (self.unlock_all_pois, 1),
                    "SURVEY_LEVEL": (self.start_max_survey_level, 1),
                },
                weight=1
            ),            
        ])        
        return tpm_constraint_list

    
    def game_objective_templates(self) -> List[GameObjectiveTemplate]:
        game_objective_templates: List[GameObjectiveTemplate] = list()

        self.skill_list = self.skills_no_dlc()
        if self.include_digiverse:
            self.skill_list.extend(self.skills_digiverse())
        if self.include_zooseum: 
            self.skill_list.extend(self.skills_zooseum())
        if self.include_fantasy: 
            self.skill_list.extend(self.skills_fantasy())
        if self.include_artyfacts: 
            self.skill_list.extend(self.skills_artyfacts())
        if self.include_rides_and_relics:
            self.skill_list.extend(self.skills_gears_and_relics())

        self.challenge_list = self.museums_popup()
        if self.include_explorer:
            self.challenge_list.extend(["Plywood Island"])

        self.museum_list = self.museums_no_dlc()
        if self.challenge_sandbox:
            self.museum_list.extend(self.museums_popup())
        if self.include_explorer and self.challenge_sandbox:
            self.museum_list.extend(["Plywood Island"])
        if self.include_zooseum:
            self.museum_list.extend(["Silverbottom Park"])
        if self.include_artyfacts:
            self.museum_list.extend(["Undee Docks"])


        self.expedition_list = self.expeditions_no_dlc()
        if self.include_fantasy:
            self.expedition_list.extend(self.expeditions_fantasy())
        if self.include_zooseum:
            self.expedition_list.extend(self.expeditions_zooseum())
        if self.include_artyfacts:
            self.expedition_list.extend(self.expeditions_artyfacts())
        if self.include_digiverse:
            self.expedition_list.extend(self.expeditions_digiverse())
        if self.include_rides_and_relics:
            self.expedition_list.extend(self.expeditions_rides_and_relics())

        self.subthemes_list = self.subthemes_no_dlc()
        if self.include_fantasy:
            self.subthemes_list.extend(self.subthemes_fantasy())
        if self.include_zooseum:
            self.subthemes_list.extend(self.subthemes_zooseum())
        if self.include_artyfacts:
            self.subthemes_list.extend(self.subthemes_artyfacts())
        if self.include_digiverse:
            self.subthemes_list.extend(self.subthemes_digiverse())
        if self.include_rides_and_relics:
            self.subthemes_list.extend(self.subthemes_rides_and_relics())

        # general goals
        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Train a staff member to level LEVEL in SKILL",
                data={
                    "LEVEL": (self.skill_training, 1),
                    "SKILL": (self.skill_list, 1)
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Reach Museum Level LEVEL",
                data={
                    "LEVEL": (self.museum_level, 1),
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Reach Museum Level LEVEL on MUSEUM",
                data={
                    "LEVEL": (self.museum_level, 1),
                    "MUSEUM": (self.museum_list, 1)
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Reach Curator Level LEVEL (or stars in any one museum if Curator Level is off)",
                data={
                    "LEVEL": (self.curator_level, 1)
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                label="Display all SUBTHEME exhibits in one museum",
                data={
                    "SUBTHEME": (self.subthemes_list, 1)
                },
                is_time_consuming=False,
                is_difficult=False,
                weight=6,
            ),
            GameObjectiveTemplate(
                            label="Get STICKERS guest stickers",
                            data={
                                "STICKERS": (self.number_stickers_guests, 1)
                            },
                            is_time_consuming=False,
                            is_difficult=False,
                            weight=6,
            ),
            GameObjectiveTemplate(
                            label="Get STICKERS golden guest stickers",
                            data={
                                "STICKERS": (self.number_stickers_guests, 1)
                            },
                            is_time_consuming=False,
                            is_difficult=False,
                            weight=6,
            ),
            GameObjectiveTemplate(
                            label="Get STICKERS feature stickers",
                            data={
                                "STICKERS": (self.number_stickers_features, 1)
                            },
                            is_time_consuming=False,
                            is_difficult=False,
                            weight=6,
            ),            
            GameObjectiveTemplate(
                            label="Get STICKERS golden feature stickers",
                            data={
                                "STICKERS": (self.number_stickers_features(), 1)
                            },
                            is_time_consuming=False,
                            is_difficult=False,
                            weight=6,
            ),            
        ])

        # Sandbox Goals
        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Get STARS Stars in MAP",
                data={
                    "STARS": (self.museum_stars, 1),
                    "MAP": (self.museum_list, 1),
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=6,
            ),
        ])

        # Challenge Goals
        if self.include_challenges:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Get MEDAL in CHALLENGE",
                    data={
                        "MEDAL": (self.challenge_medals, 1),
                        "CHALLENGE": (self.challenge_list, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=6,
                )
            ])

        # POI Goals
        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Unlock POI Points of Interest on Bone Belt",
                data={
                    "POI": (self.number_poi_bone_belt, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Unlock POI Points of Interest on Two Point Sea",
                data={
                    "POI": (self.number_poi_two_point_sea, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Unlock POI Points of Interest on Netherworld",
                data={
                    "POI": (self.number_poi_netherworld, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Unlock POI Points of Interest on Bungle Burrows",
                data={
                    "POI": (self.number_poi_bungle_burrows, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Unlock POI Points of Interest on Known Universe",
                data={
                    "POI": (self.number_poi_known_universe, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            )
        ])

        # Enlightenment
        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in Prehistory",
                data={
                    "LEVEL": (self.enlightenment_prehistory, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in Botany",
                data={
                    "LEVEL": (self.enlightenment_botany, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in Supernatural",
                data={
                    "LEVEL": (self.enlightenment_supernatural, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in Space",
                data={
                    "LEVEL": (self.enlightenment_space, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in Marine Life",
                data={
                    "LEVEL": (self.enlightenment_marine_life, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            ),            
            GameObjectiveTemplate(
                label="Reach LEVEL Enlightenment in science",
                data={
                    "LEVEL": (self.enlightenment_science, 1)
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=1,
            )
        ])        

        # Special DLC Goals
        if self.include_fantasy:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Defeat the Dragon King in Scorched Earth",
                    data={},
                    is_time_consuming=True,
                    is_difficult=True,
                    weight=3,
                ),
                GameObjectiveTemplate(
                    label="Reach LEVEL Enlightenment in Fantasy",
                    data={
                        "LEVEL": (self.enlightenment_fantasy, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),                 
                GameObjectiveTemplate(
                    label="Unlock POI Points of Interest on Scorched Earth",
                    data={
                        "POI": (self.number_poi_scorched_earth, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                )            
            ])

        if self.include_digiverse:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Clear all Points of Interest in DIGIVERSE",
                    data={
                        "DIGIVERSE": (self.digiverse_list, 1),
                    },
                    is_time_consuming=True,
                    is_difficult=True,
                    weight=3,
                ),
                GameObjectiveTemplate(
                    label="Reach LEVEL Enlightenment in Digital",
                    data={
                        "LEVEL": (self.enlightenment_digital, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Unlock POI Points of Interest on Digiverse",
                    data={
                        "POI": (self.number_poi_digiverse, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                )                
            ])

        if self.include_zooseum:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Reach LEVEL Enlightenment in Wildlife",
                    data={
                        "LEVEL": (self.enlightenment_wildlife, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),                
                GameObjectiveTemplate(
                    label="Unlock POI Points of Interest on Farflung Isles",
                    data={
                        "POI": (self.number_poi_farflung_isles, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                )                
            ])

        if self.include_artyfacts:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Unlock POI Points of Interest on Zara's Sketchbook",
                    data={
                        "POI": (self.number_poi_zaras_sketchbook, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Create a TYPE artwork of at least QUALITY quality",
                    data={
                        "TYPE": (self.art_studio_paintings, 1),
                        "QUALITY": (self.quality, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=2,
                ),     
                GameObjectiveTemplate(
                    label="Create a TYPE artwork made from MATERIAL of at least QUALITY quality",
                    data={
                        "TYPE": (self.art_studio_sculptures, 1),
                        "MATERIAL": (self.art_materials, 1),
                        "QUALITY": (self.quality, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=2,
                ),
                GameObjectiveTemplate(
                    label="Create a TYPE artwork evoking EMOTION of at least QUALITY quality",
                    data={
                        "TYPE": (self.art_studio_paintings, 1),
                        "EMOTION": (self.art_emotions, 1),
                        "QUALITY": (self.quality, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=2,
                ),     
                GameObjectiveTemplate(
                    label="Create a TYPE artwork evoking EMOTION made from MATERIAL of at least QUALITY quality",
                    data={
                        "TYPE": (self.art_studio_sculptures, 1),
                        "EMOTION": (self.art_emotions, 1),
                        "MATERIAL": (self.art_materials, 1),
                        "QUALITY": (self.quality, 1)
                    },
                    is_time_consuming=False,
                    is_difficult=False,
                    weight=2,
                ),                                              
            ])            

        if self.include_rides_and_relics:
            game_objective_templates.extend([
                GameObjectiveTemplate(
                    label="Reach LEVEL Enlightenment in Fairgrounds",
                    data={
                        "LEVEL": (self.enlightenment_fairground, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),                
                GameObjectiveTemplate(
                    label="Unlock POI Points of Interest on Gearbox Fairground",
                    data={
                        "POI": (self.number_poi_gearbox_fairground, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Unlock all mascot costumes",
                    data={
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Build a Rollercoaster with at least INTENSITY intensity",
                    data={
                        "INTENSITY": (self.intensity, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Build a Rollercoaster with at least FEROCITY ferocity",
                    data={
                        "FEROCITY": (self.ferocity_nausea, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),                
                GameObjectiveTemplate(
                    label="Build a Rollercoaster with at least NAUSEA nausea",
                    data={
                        "NAUSEA": (self.ferocity_nausea, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),
                GameObjectiveTemplate(
                    label="Have NUMBER rides with at least RIBBONS ribbons",
                    data={
                        "NUMBER": (self.number_rides, 1),
                        "RIBBONS": (self.ribbons, 1)
                    },
                    is_time_consuming=True,
                    is_difficult=False,
                    weight=1,
                ),                                                          
            ])

        return game_objective_templates
            
    # Property checks
    @property
    def include_loan_constraints(self) -> bool:
        return self.archipelago_options.tpm_loan_constraints.value
    @property
    def include_digiverse(self) -> bool:
        return self.archipelago_options.tpm_include_digiverse.value
    @property
    def include_zooseum(self) -> bool:
        return self.archipelago_options.tpm_include_zooseum.value    
    @property
    def include_fantasy(self) -> bool:
        return self.archipelago_options.tpm_include_fantasy.value            
    @property
    def include_artyfacts(self) -> bool:
        return self.archipelago_options.tpm_include_fantasy.value
    @property
    def include_explorer(self) -> bool:
        return self.archipelago_options.tpm_include_explorer.value
    @property
    def include_challenges(self) -> bool:
        return self.archipelago_options.tpm_include_challenges.value
    @property
    def include_rides_and_relics(self) -> bool:
        return self.archipelago_options.tpm_include_rides_and_relics.value
    @property
    def challenge_sandbox(self) -> bool:
        return self.archipelago_options.tpm_challenge_sandbox.value
    @property
    def max_curator_level(self) -> int:
        return self.archipelago_options.tpm_max_curator_level.value
    @property
    def max_museum_level(self) -> int:
        return self.archipelago_options.tpm_max_museum_level.value
    @property
    def max_stars(self) -> int:
        return self.archipelago_options.tpm_max_stars.value
    
       
    # Ranges
    def starting_cash(self) -> range:
        return range(0, 100000, 10000)   
    def starting_kudosh(self) -> range:
        return range(0, 500, 50) 
    def donation_multiplier(self) -> range:
        return range(0, 200, 2) 
    def salary_multiplier(self) -> range:
        return range(0, 200, 2)
    def minimum_monthly_grant(self) -> range:
        return range(0, 10000, 1000)
    def maximum_monthly_grant(self) -> range:
        return range(0, 10000, 1000)
    def skill_training(self) -> range:
        return range(1, 3, 1)
    def curator_level(self) -> range:
        return range(1, self.max_curator_level, 1)
    def museum_level(self) -> range:
        return range(5, self.max_museum_level, 1)
    def museum_stars(self) -> range:
        return range(1, self.max_stars, 1)

    def number_poi_bone_belt(self) -> range:
        return range(1, 38, 1)
    def number_poi_two_point_sea(self) -> range:
        return range(1, 35, 1)
    def number_poi_netherworld(self) -> range:
        return range(1, 28, 1)
    def number_poi_bungle_burrows(self) -> range:
        return range(1, 35, 1)
    def number_poi_known_universe(self) -> range:
        return range(1, 17, 1)    
    def number_poi_digiverse(self) -> range:
        return range(1, 25, 1)    
    def number_poi_scorched_earth(self) -> range:
        return range(1, 30, 1)    
    def number_poi_farflung_isles(self) -> range:
        return range(1, 25, 1)    
    def number_poi_zaras_sketchbook(self) -> range:
        return range(1, 20, 1)    
    def number_poi_gearbox_fairground(self) -> range:
        return range(1, 26, 1)        

    def number_stickers_guests(self) -> range:
        return range(1, 26, 1)
    def number_stickers_features(self) -> range:
        return range(1, 57, 1)
    
        

    def enlightenment_prehistory(self) -> range:
            return range(1, 50, 1)
    def enlightenment_botany(self) -> range:
            return range(1, 40, 1)
    def enlightenment_supernatural(self) -> range:
            return range(1, 50, 1)
    def enlightenment_marine_life(self) -> range:
            return range(1, 50, 1)
    def enlightenment_science(self) -> range:
            return range(1, 20, 1)
    def enlightenment_space(self) -> range:
            return range(1, 50, 1)
    def enlightenment_digital(self) -> range:
            return range(1, 12, 1)
    def enlightenment_fantasy(self) -> range:
            return range(1, 50, 1)
    def enlightenment_wildlife(self) -> range:
            return range(1, 25, 1)
    def enlightenment_fairground(self) -> range:
            return range(1, 17, 1)
    
    def starting_cash_creative(self) -> range:
        return range(0, 2000000, 200000)   
    def starting_kudosh_creative(self) -> range:
        return range(0, 10000, 1000) 
    def starting_cash_career(self) -> range:
        return range(0, 500000, 50000)   
    def starting_kudosh_career(self) -> range:
        return range(0, 1000, 100) 

    def ferocity_nausea(self) -> range:
        return range(0, 100, 1)
    def intensity(self) -> range:
        return range(0, 200, 1)
    def ribbons(self) -> range:
        return range(0, 3, 1)
    def number_rides(self) -> range:
        return range(0, 10, 1)

    
    # Data lists
    @staticmethod
    def sandbox_goal() -> List[str]:
        return ["Total Buzz", "Traditional"]    
    @staticmethod
    def thief_threat() -> List[str]:
        return ["None", "Low", "Medium", "High"]
    @staticmethod
    def lot_status() -> List[str]:
        return ["All Locked", "All Unlocked"]    
    @staticmethod    
    def disable_curator_objectives() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def unlock_kudosh_items() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def unlock_enlightenment_items() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def unlock_workshop_contraptions() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def unlock_funfair_blueprints() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def unlock_all_pois() -> List[str]:
        return ["Off", "On"]
    @staticmethod
    def start_max_survey_level() -> range:
        return ["Off", "On"]
    @staticmethod
    def skills_no_dlc() -> List[str]:
        return [
            "Aerodynamics", "Happy Thoughts", "Pilot Wings", "Analysis", "Fish Whispering", "Rapid Restauration", "Spirit Whispering", "Survey Skills", "Survival Skills", "Tour Guidelines", "Accomplished Admission", "Customer Service", "Marketing", "Fire-Resistance", "Ghost Capture", "Mechanics", "Workshop", "Camera Room", "Strolling Surveillance"
        ]    
    @staticmethod
    def skills_digiverse() -> List[str]:
        return [
            "Cult of the Museum", "Button Master"
        ]            
    @staticmethod
    def skills_artyfacts() -> List[str]:
        return [
            "2D Art", "3D Art", "Emotional Intelligence", "Modelling"
        ]
    @staticmethod
    def skills_zooseum() -> List[str]:
        return [
            "Animal Analysis", "Macro Zoology", "Micro-Zoology"
        ] 
         
    @staticmethod
    def skills_fantasy() -> List[str]:
        return [
            "Potion Master"
        ]     
    @staticmethod
    def skills_gears_and_relics() -> List[str]:
        return [
            "Complex Constructions"
        ]         
    @staticmethod
    def museums_no_dlc() -> List[str]:
        return [
            "Memento Mile", "Passwater Cove", "Wailon Lodge", "Bungle Wastelands", "Pebberley Heights", "Pointy Mountains"
        ]
    @staticmethod
    def museums_popup() -> List[str]:
        return [
            "County Archives", "Remote Rock", "Elementary Shoal"
        ]            
    @staticmethod
    def challenge_medals() -> List[str]:
        return [
            "Bronze", "Silver", "Gold"
        ]

    @staticmethod
    def expeditions_no_dlc() -> List[str]:
        return [
            "Bone Belt", "Two Point Sea", "Netherworld", "Bungle Burrows", "Known Universe"
        ]
    @staticmethod
    def expeditions_digiverse() -> List[str]:
        return [
            "Digiverse"
        ]
    @staticmethod
    def expeditions_zooseum() -> List[str]:
        return [
            "Farflung Isles"
        ]
    @staticmethod
    def expeditions_fantasy() -> List[str]:
        return [
            "Scorched Earth"
        ]
    @staticmethod
    def expeditions_artyfacts() -> List[str]:
        return [
            "Zara's Sketchbook"
        ]
    @staticmethod
    def expeditions_rides_and_relics() -> List[str]:
        return [
            "Gearbox Fairgrounds"
        ]    
    @staticmethod
    def digiverse_list() -> List[str]:
        return [
            "Meat Wizard", "Dredge", "Vampire Survivors", "Revenge of the savage Planet", "Angry Birds", "Dave The Diver", "Cult of the Lamb"
        ]
    @staticmethod
    def subthemes_no_dlc() -> List[str]:
        return [
            "Man-Eating Plants", "Edible Plants", "Mountainous Plants", "Tropical Plants", "Foreign Flora", "Interactive Display (Botany)", "Temperate Fish", "Tropical Fish", "Coldwater Fish", "Sea Monsters", "Wetlantean Artefacts", "Wetlantean Ruins", "Interactive Displays (Marine Life)", "Cursed Objects", "Ghost Dusting Equipment", "Famous Possessions", "Famous Spirits", "Famous Spirits", "Industrial Age Spirits", "Natural Spirits", "Dark Age Spirits", "Sunken Spirits", "Interactive Displays (Supernatural)", "Classic Contraptions", "Custom Contraptions", "Interactive Displays (General)", "Reward Exhibit", "Astral Anomalies", "Cheese-Moonger Artefacts", "Frogborne Artefacts", "Space Gibbon Artefacts", "Space Junk", "Interactive Displays (Space)", "Dinosaur Bones", "Fossils", "Frozen Finds", "Ancient Inventions", "Preserved History", "Prehistoric Mysteries", "Interactive Displays (Prehistory)"
        ]
    @staticmethod
    def subthemes_digiverse() -> List[str]:
        return [
            "Cult of the Museum", "Meat Wizard", "Relics", "Pig Fortresses", "Interactive Displays (Digiverse)"
        ]
    @staticmethod
    def subthemes_rides_and_relics() -> List[str]:
        return [
            "Antique Amusements", "Inventive Inventions", "Roller Coasters", "Manic Machinations", "Interactive Displays (Rides and Relics)"
        ]
    @staticmethod
    def subthemes_fantasy() -> List[str]:
        return [
            "Canon Fodder", "Dwarven Devices", "Enchanting Items", "Mythical Gear", "Interactive Dispalays (Fantasy)"
        ]
    @staticmethod
    def subthemes_zooseum() -> List[str]:
        return [
            "Aves", "Canidae", "Felidae", "Inanimata", "Insecta", "Mammelia Majoris", "Mammelia Minoris", "Reptilia", "Ursidae", "Interactive Displays (Wildlife)"
        ]
    @staticmethod
    def subthemes_artyfacts() -> List[str]:
        return [
            "Famous Art", "Interactive Art", "Interactive Displays (Art)"
        ]
    @staticmethod
    def quality() -> List[str]:
        return [
            "Average","Great", "Epic", "Pristine"
        ]
    @staticmethod
    def art_emotions() -> List[str]:
            return [
                "Disgust", "Humour", "Joy", "Sophistication", "Sorrow", "Rage", "Romance"
            ]
    @staticmethod
    def art_studio_paintings() -> List[str]:
        return [
            "Painting", "Portrait"
        ]
    @staticmethod
    def art_studio_sculptures() -> List[str]:
        return [
            "Sculpture", "Statue"
        ]    
    @staticmethod
    def art_materials() -> List[str]:
        return [
            "Clay","Bronze", "Marbel"
        ]    
    @staticmethod
    def loan_constraints() -> List[str]:
        return [
            "without taking a loan", "without going bankrupt", "without taking a loan or going bankrupt"
        ]

    def starting_cash_formatted(self) -> list[str]:
        return [f"{amount:,}" for amount in self.starting_cash()]
    def starting_cash_creative_formatted(self) -> list[str]:
            return [f"{amount:,}" for amount in self.starting_cash_creative()]
    def starting_cash_career_formatted(self) -> list[str]:
            return [f"{amount:,}" for amount in self.starting_cash_career()]
            


# Archipelago Options 
class TpmIncludeChallenges(DefaultOnToggle):
    """Include Challenge Mode Goals"""
    display_name = "Include Challenge Mode Goals"
class TpmChallengeSandbox(DefaultOnToggle):
    """Include the Pop-Up Museums for Star Goals in Sandbox Mode"""
    display_name = "Include Challenges in Sandbox"
class TpmLoanConstraints(DefaultOnToggle):
    """Include Loan Constraints for Objectives"""
    display_name = "Include Loan Constraints for Objectives"    
class TpmIncludeExplorer(DefaultOnToggle):
    """Include Explorer Add On Content"""
    display_name = "Include Explorer Add On Content"
class TpmIncludeZooseum(DefaultOnToggle):
    """Include Farflung Isles, Silverbottom Park, Zooology Exhibits, and Skills."""
    display_name = "Include Zooseum Content"
class TpmIncludeFantasy(DefaultOnToggle):
    """Include Fantasy Experts, Scorched Earth, and Exhibits"""
    display_name = "Include Fantasy Finds Content"
class TpmIncludeArtyfacts(DefaultOnToggle):
    """Include Artyfacts Exhibits and Skills"""
    display_name = "Include Artyfacts Content"
class TpmIncludeDigiverse(DefaultOnToggle):
    """Include Digiverse Exhibits and Skills"""
    display_name = "Include Digiverse Content"    
class TpmIncludeRidesAndRelics(DefaultOnToggle):
    """Include Rides and Relics Map, Exhibits, and Skills"""
    display_name = "Include Rides and Relics Content"

class TpmMaxCuratorLevel(NamedRange):
    """
    Highest Curator Level for Objectives 
    """
    display_name = "Highest Curator Level"
    default = 15
    range_start = 1
    range_end = 50
class TpmMaxMuseumLevel(NamedRange):
    """
    Highest Museum Level for Objectives 
    """
    display_name = "Highest Museum Level"
    default = 50
    range_start = 10
    range_end = 100
class TpmMaxStars(NamedRange):
    """
    Highest Stars for Objectives 
    """
    display_name = "Highest Stars"
    default = 5
    range_start = 1
    range_end = 50


