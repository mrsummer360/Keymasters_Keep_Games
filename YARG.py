from __future__ import annotations

import functools, random
from typing import List, Dict, Set

from dataclasses import dataclass

from Options import Toggle, NamedRange, OptionList, FreeText

from ..game import Game
from ..game_objective_template import GameObjectiveTemplate

from ..enums import KeymastersKeepGamePlatforms

@dataclass
class YargArchipelagoOptions:
    yarg_songlist: YargSongList
    yarg_songfile: YargSongFile
    yarg_setlists: YargSetlists
    yarg_setfile: YargSetFile
    yarg_use_files: YargUseFiles
    yarg_show_min_length: YargShowMinLength
    yarg_show_max_length: YargShowMaxLength


class YargGame(Game):
    name = "YARG"
    platform = KeymastersKeepGamePlatforms.PC

    is_adult_only_or_unrated = False

    options_cls = YargArchipelagoOptions

    # Constraints
    def optional_game_constraint_templates(self) -> list[GameObjectiveTemplate]:
       
        return []

    
    def game_objective_templates(self) -> List[GameObjectiveTemplate]:
        game_objective_templates: List[GameObjectiveTemplate] = list()

        game_objective_templates.extend([
            GameObjectiveTemplate(
                label="Play SONG",
                data={
                    "SONG": (self.y_songlist, 1),
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=40,
            ),
            GameObjectiveTemplate(
                label="Play a song from SETLIST",
                data={
                    "SETLIST": (self.y_setlists, 1),
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=20,
            ),
            GameObjectiveTemplate(
                label="Play a show with NUMSONGS songs",
                data={
                    "NUMSONGS": (self.show_length(), 1),
                },
                is_time_consuming=True,
                is_difficult=False,
                weight=10,
            ),
        ])

        return game_objective_templates
            
    # Property checks
    @property
    def y_songlist(self) -> List[str]:
        if (self.archipelago_options.yarg_use_files.value and self.archipelago_options.yarg_songfile.value):
            songlist_file = self.archipelago_options.yarg_songfile.value
            try:
                with open(songlist_file, "r", encoding="utf-8") as f:
                    return [line.strip() for line in f if line.strip()]
            except Exception as e:
                raise RuntimeError(f"Failed to read songlist file '{songlist_file}': {e}")
        else:
            return self.archipelago_options.yarg_songlist.value
    @property
    def y_setlists(self) -> List[str]:
        if (self.archipelago_options.yarg_use_files.value and self.archipelago_options.yarg_setfile.value):
            setlist_file = self.archipelago_options.yarg_setfile.value
            try:
                with open(setlist_file, "r", encoding="utf-8") as f:
                    return [line.strip() for line in f if line.strip()]
            except Exception as e:
                raise RuntimeError(f"Failed to read setlist file '{setlist_file}': {e}")
        else:
            return self.archipelago_options.yarg_setlists.value

    def show_length(self) -> range:
        return range(self.archipelago_options.yarg_show_min_length.value, self.archipelago_options.yarg_show_max_length.value)


# Archipelago Options 
class YargSongList(OptionList):
    """Songs to include"""
    display_name = "Songs to include"
    default = []

class YargSetlists(OptionList):
    """Setlists to include"""
    display_name = "Setlists to include"
    default = ['YARG Official Setlist']

class YargSongFile(FreeText):
    """Path to the songlist file"""
    display_name = "Songlist file"
    default = ""

class YargSetFile(FreeText):
    """Path to the setlist file"""
    display_name = "Setlist file"
    default = ""

class YargShowMinLength(NamedRange):
    """Minimum length of a show in songs"""
    display_name = "Minimum length of a show in songs"
    range_start = 1
    range_end = 60
    default = 1

class YargShowMaxLength(NamedRange):
    """Maximum length of a show in songs"""
    display_name = "Maximum length of a show in songs"
    range_start = 1
    range_end = 60
    default = 5

class YargUseFiles(Toggle):
    """Use songlist and setlist files instead of the default lists"""
    display_name = "Use songlist and setlist files"
    default = False