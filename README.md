# Keymasters_Keep_Games
mrsummer360's game implementations for [Keymaster's Keep](https://github.com/SerpentAI/Archipelago/releases?q=keymaster%27s+keep), a game mode for [Archipelago Multiworld](https://www.archipelago.gg)

## Installation

1. [Install Archipelago](https://archipelago.gg/tutorial/Archipelago/setup_en).
2. Add the [Keymaster's Keep `.apworld` file](https://github.com/silasary/Archipelago/releases?q=keymaster%27s&expanded=true) into Archipelago's `worlds/` folder.
3. Run the Archipelago Launcher. A new `keymasters_keep/` folder will be created.
4. Download the `.py` files for the games you wish to add to the game pool, and place them into the `keymasters_keep/` folder.
5. Restart the Archipelago Launcher and open 'Generate Template Options'. The `Players/Templates/Keymaster's Keep.yaml` file will now contain the customisable settings for each implementation installed.

## KMK Codex Entries

### Dynasty Warriors 3
__Version:__ 1.0

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/DW3.py)

__Description:__
Dynasty Warriors 3 is a hack-and-slash action game set during the Three Kingdoms period of Chinese history. Players choose a general and fight through large battles, defeating enemy officers and forces. Xtreme Legends expands the game with additional Musou Mode characters and stages.

__KMK Implementation:__
Objectives cover playing as generals in Musou Mode or Free Play, with Free Play objectives also selecting a stage. Some objectives set a minimum difficulty. Xtreme Legends objectives and its unique items are included when the expansion option is enabled; unique-item objectives can also be enabled separately.
The implementation was made with the PS2 version in mind, should be compatible with the remastered version though. 

__Recommended Custom Rules:__
Enable the Xtreme Legends option only if you have access to the expansion. Complete each objective using the specified general, mode, and stage; difficulty objectives mean that difficulty or higher.

#### Objectives
1. Musou Mode
    - Play as GENERAL in Musou Mode, optionally on a specified minimum difficulty
2. Free Play Mode
    - Play as GENERAL on STAGE, optionally on a specified minimum difficulty
3. Unique Items
    - Obtain UNIQUE (base game or Xtreme Legends)

### Death Stranding
__Version:__ 1.1

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/deathstranding.py)

__Update History:__
1.1: Added premium and S-rank deliveries, standard order types, shared-content deliveries, and catcher encounters.

__Description:__
Death Stranding is an open-world action game about reconnecting isolated settlements and facilities across a fractured United States by completing deliveries and building shared infrastructure. Players balance cargo, terrain, weather, and enemy encounters while restoring the Chiral Network and developing useful structures throughout the world.

__KMK Implementation:__
The implementation generates objectives focused on deliveries, structures, Highway repair, and replayable combat nightmares. Base-game structures and war-era nightmares are always available, while Director’s Cut content can be enabled to add Cargo Catapult, Jump Ramp, and Chiral Bridge constructions as well as BT and Higgs nightmare battles. Since I don't own the Director's Cut myself and could only find that it adds "Five new replayable Nightmare Battles from the Port Knot one to the Final one" I couldn't use accurate names for the Nightmare Battle Replays. Feel free to dm me the actual names so I can fix them. 

#### Objectives
1. Deliveries
   - Complete a delivery to DESTINATION
   - Complete a premium delivery to DESTINATION
   - Complete a TYPE (Timed, Heavy, Recovery, or Sensitive)
   - Complete a premium TYPE
   - Complete a standard or premium delivery to DESTINATION with an S Rank
   - Complete a standard or premium TYPE with an S Rank
   - Complete a delivery for another player
2. Construction
   - Build CONSTRUCTION
   - Build and fully upgrade CONSTRUCTION
   - Build or repair a Highway section
3. Nightmares
   - Replay the Nightmare NIGHTMARE
   - Replay the NIGHTMARE (Director’s Cut)
4. Combat
   - Beat a CATCHER catcher encounter

### No Man's Sky
__Version:__ 1.0  

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/nms.py)  

__Description:__  
No Man's Sky is a vast science fiction survival and exploration game set in a procedurally generated universe containing over 18 quintillion unique planets. Players take on the role of a space explorer, hopping between worlds to gather resources, upgrade their ship and equipment, uncover ancient alien lore, and gradually unravel the mysteries at the heart of the cosmos. Each planet offers its own distinct ecosystem, creatures, and hazards, ensuring no two worlds feel quite alike. The game supports both solo and multiplayer experiences, and has evolved dramatically since its 2016 launch — with Hello Games continuously releasing free updates that have added base building, underwater exploration, living ships, and much more.

__KMK Implementation:__  
The implementation includes various challenges across all areas of the gameplay. They are divided into categories, that can be individually activated and configured with minimum and maximum boundaries. 
For more background on some of the goals (like interactions with certain animal categories or portal sequences) see [No Man's Sky wiki](https://nomanssky.fandom.com/wiki/Product)

#### Objectives
1. Scanning
    - Scan QUANTITY SCANTYPE
    - Visit QUANTITY planets and scan at least one SCANTYPE
    - Scan all Wildlife on QUANTITY planets
2. Elements
    - Gather or Synthesize QUANTITY ELEMENT
3. Languages
    - Learn QUANTITY words in any language
    - Learn QUANTITY words of LANGUAGE (common languages)
    - Learn QUANTITY words of LANGUAGE (special languages like Atlas)
4. Upgrades
    - Install a UPGRADECLASS UPGRADETYPE upgrade
    - Upgrade your UPGRADETYPE inventory QUANTITY times
    - Install a Survey Device in any Multitool
    - Get QUANTITY BLUEPRINTTYPE Blueprints
    - Learn QUANTITY Blueprints of any kind
5. Animals
    - Tame QUANTITY different animal species
    - Breed QUANTITY eggs
    - ACTION QUANTITY ANIMALTYPE
    - Collect QUANTITY of animal dung from any animal
6. Freighters
    - Recruit a UPGRADECLASS Freighter Flagship
    - Fully explore (all rooms and goals) a derelict freighter
    - Discover and loot a crashed freighter
    - Discover and loot a crashed freighter under water
    - Recruit QUANTITY frigates of any type
    - Recruit QUANTITY TYPE frigates
7. Exploration
    - Visit QUANTITY different systems
    - Visit a TYPE star system
    - Discover an interstellar anomaly
    - Fly through a black hole
    - Meet an abysmal horror in space
    - Travel through a portal to LOCATION (specific locations can be deactivated, see wiki for portal glyph nomination)
    - Land on a TYPE planet
8. Vehicles
    - Get an Exo-Vehicle
    - Get a TYPE Exo-Vehicle
9. Bases
    - Build a base teleporter
    - Build or extend a TYPE base with at least QUANTITY base parts
    - Unlock QUANTITY base blueprints
    - Build a working Energy Extractor
    - Build a working Gas Extractor
    - Build a working Mineral Extractor
10. Junk
    - Gather or Synthesize QUANTITY ELEMENT (junk only)
11. Landmarks
    - Visit a TYPE on any planet
12. Combat
    - Kill at least QUANTITY of TYPE
    - Save a Freighter from Pirates
    - Destroy a pirate Dreadnaught
    - Raid a freighter
    - Kill QUANTITY creatures and/or security bots on derelict freighters
13. Artifacts
    - Gather QUANTITY RARITY TYPE
    - Obtain a RARITY ancient skeleton
14. Harvesting
    - Harvest QUANTITY TYPE (Regular crops)
    - Harvest QUANTITY TYPE (Special plants like Nipnip or Gravitino Balls)
15. Special
    - Harvest QUANTITY TYPE (special elements like Hexite)
16. Missions
    - Complete QUANTITY missions for the FACTION
    - Complete QUANTITY TYPE missions
17. Quests
    - Complete the quest line TYPE 
18. Galaxy Center
    - Reach the center of the galaxy without deliberately teleporting close to it
19. Fishing
    - Catch at least QUANTITY SIZE TYPE
    - Fish up at least QUANTITY flotsam
20. Cooking
    - Cook TYPE
21. Settlement
    - Become Overseer of a Settlement
    - Clear your Settlement's debt
    - Make a settlement decision
    - Build a TYPE in your settlement
    - Upgrade a TYPE in your settlement to RANK
22. Corvette
    - Build a corvette
    - Build a RANK corvette
23. Crafting
    - Craft all Atlas Passes
    - Craft a fusion ignitor

### Spoonacular
__Version:__ 1.0  
__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/spoonacular.py)  
__Description:__   
The Spoonacular API is a comprehensive food and recipe data platform that gives developers access to an extensive database of recipes, ingredients, nutritional information, and meal planning tools. It enables applications to search and filter recipes by cuisine, diet, allergens, and available ingredients, as well as retrieve detailed nutritional breakdowns, wine pairings, and even grocery product data. Whether you're building a meal planner, a fitness tracker, or a cooking app, Spoonacular provides the data infrastructure to power rich, food-focused experiences with minimal effort.

__KMK Implementation:__  
This implementation uses the random_recipe API to fetch random recipes which should be cooked in order to fulfill the objective. The API call supports basic caching to limit API credit usage, the calls can be made with included and excluded tags. 

#### Objectives
Cook RECIPE
Cook anything or set API key and try again (is generated when invalid or no API key is set)

RECIPE is split into recipe name and a link to the recipe itself.

#### Configuration
- Spoonacular API Key
- Included and excluded tags
- Number of recipes to fetch
- Ignore-cache option for forcing fresh API requests


### Two Point Campus
__Version:__ 1.0

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/twopointcampus.py)

__Description:__
Two Point Campus is a management and simulation game about building and running your own university. Players design campuses, construct and upgrade rooms, hire and train staff, and offer a wide range of courses (from Wizardry and Spy School to Robotics and Gastronomy) to attract and educate students. Success is measured through Prestige, reputation, and star ratings as campuses grow from modest single-course schools into sprawling, fully-equipped institutions. Three expansions, Space Academy, School Spirits, and Medical School, add their own courses, skills, and mechanics on top of the base game. The game supports both a structured Career mode and a fully customizable Sandbox mode, where starting funds, disasters, invasions, and other conditions can all be tuned by the player.
__KMK Implementation:__
The implementation covers staff training, room and campus progression, course leveling, competitions, finances, and sandbox/challenge-specific goals. Objectives are split so the base game and each DLC can be individually included or excluded, and skill/room/course pools are weighted so that shorter DLC lists aren't drowned out by the much larger base game list. Some objective ranges are further split into Standard, Time Consuming, and Difficult bands based on how much of a system's cap they demand. Sandbox goals can additionally be paired with a set of Additional Optional Challenges drawn from the game's own Sandbox customization settings (disasters, invasions, starting funds, income multiplier, temperature, and more)
The Objectives are optimized for play in a Sandbox setting, but all goals should be generic enough to be achieved in any game mode. Challenge mode and Sandbox specific goals and constraints can be deactivated through the configuration. 
The configuration also allows deactivation of DLC content by pack.

#### Objectives
1. Staff Objectives
   - Train a staff member to LEVEL in SKILL (DLC Skills are added if the pack is activated)
   - Hire a specific staff member
2. Level and Prestige (Some level goals are separate and marked as Time Consuming / Difficult)
   - Reach LEVEL Prestige in ROOMTYPE (DLC Rooms are added if the pack is activated)
   - Reach LEVEL Campus Level (any map)
   - Reach LEVEL Campus Level on MAP (DLC Campuses are added if the pack is activated)
   - Level up COURSE to LEVEL (DLC Courses are added, if the pack is activated)
3. Events
   - Win COMPETITION (Space Battle is added, if Space Academy DLC is activated)
   - Catch all intruders during an invasion
4. Finances
   - Have more than AMOUNT money
5. Sandbox Progress (Can be separately enabled in the YAML)
   - Get STARS on MAP with GOAL (DLC campuses are added, if the pack is activated, 3 Stars is considered Time Consuming)
6. Challenges (Can be separately enabled in the YAML)
   - Get a MEDAL Medal in CHALLENGE (Gradeyard Shift is added, if School Spirit DLC is activated)

#### Optional Challenges
The Optional Challenges are currently revolving around playing in Sandbox mode, and are therefore only available if the Sandbox mode is activated in the YAML.
 - Disasters enabled
 - Invaders enabled
 - VIP Visits enabled / disabled
 - Staff Requests enabled / disabled
 - Start with CASH amount
 - Start with KUDOSH amount
 - Start with INCOME Income Multiplier
 - Start with ALLOWANCE monthly allowance
 - Start with Specific Temperature
 - Start with CP Course Points
 - Use a specific Sandbox mode Custom setting (includes all of the settings above)

### Two Point Hospital
__Version:__ 1.4

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/twopointhospital.py)

__Update History:__
1.4: Added new Digiverse POIs from version 13.0

__Description:__
Two Point Hospital is a management simulation game about building, expanding, and running a successful hospital. Players must design facilities, hire and train staff, cure a wide variety of illnesses, manage finances, and balance patient care with reputation and prestige. The base game is supported by several DLC packs that add new hospital maps, rooms, skills, and unique gameplay content. The game is often played in a Sandbox-style setup, where the player can tune many systems such as starting money, cash flow, disasters, epidemics, and hospital difficulty.

__KMK Implementation:__
The implementation is centered around generic hospital progression and sandbox challenge goals. It includes staff training targets, room and hospital level progression, prestige milestones, money thresholds, epidemic clearing, and custom sandbox goals that can be individually activated. The DLC packs can be toggled on or off independently, which alters the available skill, room, and hospital pools used in the generated objectives.

#### Objectives
1. Hospital Progression
   - Get Hospital Level LEVEL
   - Get Hospital Level LEVEL on MAP
2. Staff Training
   - Train a staff member to LEVEL in SKILL
   - Train a staff member in SKILL
3. Prestige and Rooms
   - Reach Prestige Level LEVEL with ROOM
4. Events and Finances
   - Clear an Epidemic
   - Have CASH amount
5. Sandbox Progress (Can be separately enabled in the YAML)
   - Get STARS Stars in MAP with GOAL
   - Get 3 Stars in MAP with GOAL

#### Optional Challenges
The Optional Challenges are tied to Sandbox mode and are therefore only available if the Sandbox mode is activated in the YAML.
 - Include Sandbox Mode Goals
 - Include Bigfoot DLC
 - Include Pebberley Island DLC
 - Include Close Encounters DLC
 - Include Off the Grid DLC
 - Include Culture Shock DLC
 - Include A Stitch in Time DLC
 - Include Speedy Recovery DLC
 - Disasters enabled
 - Auto-Unlocks disabled
 - Epidemics enabled
 - VIP Visits enabled / disabled
 - Staff Requests enabled / disabled
 - Start with CASH amount
 - Start with KUDOSH amount
 - Start with INCOME income multiplier
 - Start with Specific Temperature
 - Use a specific Sandbox mode custom setting (includes all of the settings above)

### Two Point Museum
__Version:__ 1.4

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/twopointmuseum.py)

__Description:__
Two Point Museum is a management simulation game about building, expanding, and running a successful museum. Players must design facilities, hire and train staff, curate a wide variety of exhibits, manage finances, and lead expeditions to recover rare artefacts. The base game is supported by several DLC packs that add new museums, expedition maps, rooms, skills, and unique gameplay content. The game is often played in a Sandbox-style setup, where the player can tune many systems.

__KMK Implementation:__
The implementation is centered around generic museum progression and sandbox challenge goals. It includes staff training targets, museum level progression, Curator Level milestones, Skill training, Map exploration, and custom sandbox goals that can be individually activated. The DLC packs can be toggled on or off independently, which alters the available skills, expedition maps, and museum pools used in the generated objectives. Each room has optional constraints, with basic configuration and customized configurations for each difficulty. 

__Recommended Custom Rules:__
Popup Museum badges only can be earned in Campaign mode.
When using the optional constraints, if curator level is needed and the setting doesn't have the curator level constraints enabled, take the second number in the stars counter (the total number of stars across all museums) instead. 
When the objective is to display all items within one category, use the sticker album for the category. If you want an extra challenge, look for secret items within the category on the Wiki, many Digiverse exhibits are not shown as silhuettes in the sticker album. 
If all enlightenment items are unlocked, use Max + Required Enlightenment (for example Prehistory goes to 50, if everything is unlocked and something is analyzed for extra knowledge, it goes to 51, 52, ...) This might be bugged though, so it can appear as the multiple of the maximum. It's still possible to calculate the enlightenment level.

#### Objectives
1. Museum Progression
   - Get Museum Level LEVEL
   - Get Museum Level LEVEL on MAP
2. Staff Training
   - Train a staff member to LEVEL in SKILL
3. Curator Level
   - Reach Curator Level LEVEL
4. Exploration
   - Unlock POIs Points of Interest on MAP
   - Display all SUBTHEME exhibits in one museum
5. Stars
   - Get STARS Stars in MAP
6. Art
   - Create ARTWORK of QUALITY quality
    - Create ARTWORK made out of MATERIAL of QUALITY quality



### YARG
__Version:__ 1.0

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/YARG.py)

__Description:__
YARG (Yet Another Rhythm Game) is a rhythm game that lets players perform songs across supported instruments and setlists. The Keymaster's Keep implementation generates flexible music objectives using configurable song and setlist pools. While the implementation was made with YARG in mind, it should also work with other rythm games like Rock Band 4, due to its' open nature. An extraction script for YARG was included, that can be pointed to the YARG setlists, as well as folders containing Clone Hero export folders, to create a file that can be used with the implementation. 

__KMK Implementation:__
This implementation selects songs and setlists from a built-in configurable list or from text files. It can also generate show-length objectives within a configurable minimum and maximum number of songs. When file-based lists are enabled, the implementation reads one song or setlist per non-empty line from the selected files.

#### Objectives
1. Song
   - Play SONG
2. Setlist
   - Play a song from SETLIST
3. Show
   - Play a show with NUMSONGS songs

#### Configuration
- Songs to include
- Setlists to include
- Songlist file
- Setlist file
- Use songlist and setlist files
- Minimum length of a show in songs
- Maximum length of a show in songs


### YouTube
__Version:__ 1.0

__Download:__ [LINK](https://github.com/mrsummer360/Keymasters_Keep_Games/blob/main/YouTube.py)

__Description:__
YouTube is a video-sharing platform that provides access to a massive catalog of user-generated and professionally produced content across music, gaming, documentaries, tutorials, news, and much more. The Keymaster's Keep implementation uses the YouTube Data API to generate objectives that direct the player to watch a random, duration-filtered video based on a configurable set of search terms.

__KMK Implementation:__
This implementation uses a YouTube Data API key to discover videos via keyword search, then filters them by duration range, channel name, and batch configuration. Keyword generation supports multiple sources: Custom, Recommended, Trending, Dictionary, and combinations of those sources. The implementation also includes per-batch keyword pool sampling, batching logic, optional region and language preferences, and caching of generated video results to avoid repeated API calls when the same configuration is reused.

#### Objectives
1. Watch VIDEO
   - Watch a randomly selected video from the generated YouTube search results
   - If the API key is missing or the system cannot produce a valid result set, the generator falls back to a generic reminder objective

#### Configuration Highlights
- YouTube API Key
- Keyword Mode (Custom, Recommended, Trending, Dictionary, or a combination)
- Custom Keywords
- Absolute path to a one-keyword-per-line Dictionary file
- Keyword Pool Size Per Batch
- Number of Batches
- Batch Size
- Minimum and Maximum Video Length
- Optional Channel Name filter
- Optional Region Code(s) for Trends and YouTube requests
- Optional Language Code(s) for Trends and YouTube requests