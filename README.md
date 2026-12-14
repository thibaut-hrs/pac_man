* This project has been created as part of the 42 curriculum by <thours>, <ikryvenk> *

# Description

In this project, we created a complete and playable **Pac-Man** game in Python, using object-oriented programming, a pygame but with only function that has equivalent in MLX, and a modular, reusable architecture. We created also a cheat mode to facilitate a peer review.

# Instructions

We creaed a Makefile, so inside you have:

- 'make install' to install all nessaissary packages
- 'make run' to lauch our programme, with config file by default
- 'make lint' to chekc all the norm flake8 and mypy.
- 'debug' to launch debuger
- 'clean' to delete all unnessaisary files

If you want to start our programme without makefile, you can write 'python3 pac-man.py' so config.json will be used by default. or 'python3 pac-man.py <your_config_file.json>' to start a programme with your config file.

# Configuration

In configuration file we stock and can easily change the main point of our game. It has to be a json file.

here is an example of this config file:

'
{
	"highscore_filename": "high_score.json",
	"levels_filename": "levels.json",
	"lives": 3,
	"pacgum": 42,
	"points_per_pacgum": 10,
	"points_per_super_pacgum": 50,
	"points_per_ghost": 200,
	"seed": 42,
	"player_speed": 2.6,
    "ghost_speed": 1.23,
	"ghost_speed_increase_ratio": 0.03,
	"level_time_ratio": 0.70
}
'

- Highscore_filename should be a file where all scores of previous player are stocked. It should contain a list with a name of player, the score and the level. (defaults: "high_score.json")
- Levels_filename should be a file where all scenarios for levels are stocked. Here is example for 1 level:
[
    {
        "number": 1,
        "size": [15, 15],
        "cherries_enabled": true,
        "cherry_ratio": 0.7,
        "points_per_cherry": 100,
        "blueberries_enabled": true,
        "blueberry_ratio": 0.3,
        "level_time_ratio": 0.94,
        "watermelons_enabled": true,
        "watermelon_ratio": 0.5,
        "speed_increase_per_watermelon": 0.02,
        "maze_color": [255, 128, 0]
    }
]

Number is the number of level, for the size you give number of row and lines, and after you give the ratio and enabled for every object, by defaut enabled is false, and ratio means how often they will appear on the map. The detailled list of object you can find in implemantation part. Ane you should put also a maze_color in RGB. (defaults: levels.json)

- lives is number of lives that you will have at the start of the game in a normal mode. (defaults: 3)

- points_per_pacgum means how much point player will receive for a pacgum (defaults: 10)

- points_per_super_pacgum means how much point player will receive for a super pacgum (defaults: 50)

- points_per_ghost means how much point player will receive for a ghost (defaults: 200)

- for seed you can chose a nuber to initialize a random.seed for the first level, after it will not affect the next levels. (defaults: 42)

- player_speed it's an integer for a player speed (defaults: 4.0)

- ghost_speed it's an integer for a ghost speed (defaults: 3.0)

- ghost_speed_increase_ration it's how often ghost will increase their speed (defaults: 0.05) (need to be chacked)

- level_time_ration means how much time you will have for each level, according to all calculation of level and map size(need to be chacked) (defaults: 1.67)

# Highscore

For handle a highscore systeme and the config.json we ask for a file where the data is stored. we parse this data only onece at the start, if there are some errors, we just go further and show nothing on a highscore section. At the end of the game in both case win or lose we ask a name of a player and after we add those data to a file. For handle the current score we have a "ScoreManager" class wiche increase the score when we call a correct method during a collision. In this way our code looks good structure, and it simple to change one values at the config file, and it will adapt.

# Maze Generation

For a maze generation we use a package that is given by school we install it using uv. After we just call this class with our parameters in get_maze.py file, and we return a map wich is list in a list with int values, In binary it has meaning
def _has_N_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a north wall"""
    return bool(cell & 1)


def _has_E_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a east wall"""
    return bool(cell & 2)


def _has_S_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a south wall"""
    return bool(cell & 4)


def _has_W_wall(cell: int) -> bool:
    """Returns True/False whether the cell has a west wall"""
    return bool(cell & 8)

# Implementation

In our game we have a main player(pacman), and 4 ghosts. Player can move with arrows or AWSD. Ghosts are moved autonomosly, every ghost has it's own point at the map, and after with BFS they find the shortest way to arive to that point, but they cannot change the dirrection to opposite dirrectly. We inspired ourself from a original pac-man:
Red ghost target a pacman dirrectly
Blue ghost target the point based on Red ghost it takes distance from red ghost to player multiple it and choose this point like target, thats why often red and blue ghost can block you from 2 side.
Pink ghost target s position 4 gap agead of the player.
Orange ghost targets the player if it is not in the sircle of radius 4 near to player, if it is, it takes randomly one of the corner.

Also in our game we add some special objects, wich can boost or do bad staff for you.
Cherry can give you points if you eat it.
Apple can give you some additional time.
Watermelon can increase a little bit permanantly your speed.
Blueberry can regain your HP.
Grape can freeze teh ghost for a few seconds.
Banana can speed you up for a few seconds.
        "cherry": textwrap.dedent("""
            Pacgums and ghosts are no longer the only way to earn points!

            This collectible may randomly appear at any time during the game.

            Make sure to pick it up to earn bonus points!
        """).strip(),
        "apple": textwrap.dedent("""
            Not bothered about the time limit yet?

            Well, it's just a matter of time, if I may say, but don't worry!

            This new collectible allows you to gain

            a few precious extra seconds.
        """).strip(),
        "watermelon": textwrap.dedent("""
            Have you noticed ? Ghosts are getting faster.

            And this is not the only bad news: It will get worse and worse!

            But you can do it too, eat a watermelon, gain speed!
        """).strip(),
        "blueberry": textwrap.dedent("""
            You can now regain your HP!

            But be carefull, this collectible is rare.

            Pick a blueberry to regain half a heart.
        """).strip(),
        "grape": textwrap.dedent("""
            This is one that the ghosts are going to hate...

            This collectible gives you the opportunity to freeze the time!

            Pick a grape, and the ghost will freeze for a few seconds.
        """).strip(),
        "banana": textwrap.dedent("""
            Slipping past ghosts just got a whole lot smoother!

            Grab a banana for a temporary burst of speed

            and leave them eating your dust for a little while.
        """).strip(),

We have also one very special object the BAT on the last level, if you could catch it you will earn so much score. but it's difficult to do, it use BFS to run away from you.

# General Software Architecture

At the start of the game we parse our config.json file, and we enter at the main loop of our game (main_visual function in visualization.py). There we initialize all needed variables, classes, like images(for images for the start screen), states(on wiche screen we are), indexes(on wich of cheat or main screen selection we are), cheatMode(wiche cheat is turned on and wich turn off), ScoreManager(to manage the scores), gameAssets(for assets to every sprite), LevelManager(class wich will manage configuration for every level) all those class are stocken in game folder. After in our main loop we handle all events depending on wich screen we are, it's generally in file handle_events, that thera are all those functions. If the player choose start the game level_manager initialize all needed information to start a game. After depending of the screen where we are we draw it, those function are stocken i draw.py or start_screeens.py or end_screens.py. When the game is going it's a little bit more complex, we check the timer, update all objects, check for collection of all things. Check collision with ghost and handle it, and after we draw all elements on the screen. And at the end win or lose we draw a screen to permit you to enter your name and save your score.
We had to overwrite some of the pygame method by those wich exists in MLX: so we created:
our own scale_image, draw_pixel, draw_line, draw_circle, draw_rectangle, draw text.

# Project Management

For our Project Management we used notion: https://app.notion.com/p/414738d9f76980e3924ed7a5f691bd94?v=414738d9f7698010a145000c8c91bac5&source=copy_link, we created different section: home, acceptace, test plan, team organisation, risk analysis, timeline and progress tracking, analysis and associated choice, but we heat a limit of used blocks so quick so it isn't perfect

# Resources

## AI usage
ai was used to help us. We used it to explain clarify some part of the subject, to understand how better build our structure of our code, to debug some more complicated part in our code, to generate some imagese and assets for our game, to correct orthographe in this Readme