"""Utilities to parse the GameList file and build in-memory game libraries.

This module exposes helpers to load games from `GameList.txt` and produce
structures used by the interactive recommender.
"""
import re
from DataStructure import Node, Linkedlist, Hashmaps

def get_game_details(request_all=True):
    """Parse 'GameList.txt' and return game data.

    Args:
        request_all (bool): If True return a dict mapping game names to detail dicts.
                            If False, return a list of game names.

    Returns:
        dict or list: Game details mapping (when request_all=True) or list of names.
    """
    game_details = {}
    game_names = []

    with open("GameList.txt", "r") as game_list:
        lines = game_list.readlines()
        game_name = ""

        # Read through every line to get the required information
        # information broken up into 3 value types:
        # - Game Name
        # - Game Achievements
        # - Game Install Size
        for i in range(len(lines)):
            # Break if the lines read are at the bottom of the file
            if len(lines) > i + 2:
                # Find game name details and clean it up
                if lines[i] == lines[i + 1]:
                    game_name = lines[i].strip("\n")
                    game_name = game_name.replace(":", "")
                    game_name = game_name.replace("™", "")
                    game_name = game_name.replace("®", "")
                    game_name = game_name.replace("—", "")

            # Reset variables on new line read
            game_size = "None"
            achievement_temp = "None"
            game_acievements = "None"

            # Find and update game achievement details and store in a temp variable
            if re.search(r"(\d+)/(None|\d+)", lines[i]):
                achievement_temp = lines[i].strip("\n")

            # Find and update game size details
            if re.search(r"(\b\d+\.?\d*)\s(MB|GB)\b", lines[i]):
                game_size = lines[i].strip("\n")

            # Condition for game achievments to set only the total amount of achievements available
            if achievement_temp == "None":
                game_acievements = "None"
            elif len(achievement_temp) <= 5:
                game_acievements = achievement_temp[-2:].strip("\n")
            elif len(achievement_temp) > 5:
                game_acievements = achievement_temp[-3:].strip("\n")

            # Check if game is already added in game_details dictionary and update details accordingly
            if not game_name in game_details.keys():
                game_name = game_name.title()
                game_names.append(game_name)
                game_details[game_name] = {"Name":game_name}

            # Final conditions before adding the information to the game_details dictionary
            if not game_acievements == "None":
                game_details[game_name]["Achievements"] = game_acievements
            if achievement_temp == "0/None":
                game_details[game_name]["Achievements"] = "None"
            if not game_size == "None":
                game_details[game_name]["Size"] = game_size

    # Return information as per input
    if request_all == True:
        return game_details 
    else:
        return game_names


def create_game_variables(game_list):
    game_varibles = []
    for f_game in game_list:
        # Set a format for the variable names
        game_var_name = f_game.replace(" ", "_")
        game_varibles.append(f"{game_var_name.lower()} = {game_list[f_game]}")
    return game_varibles

def print_variable_names(game_list):
    current_game_variables = create_game_variables(game_list)
    current_game_variables.sort()
    for game_var in current_game_variables:
        game_var = game_var.strip()
        print(game_var)

def print_names(game_list):
    if type(game_list) == type(list):
        game_list.sort()
    for game_name in game_list:
        game_name = game_name.strip()
        print(f'"{game_name}"')

def print_game_details(game_list):
    for game in game_list:
        print(game_list[game])

def create_hash_library(game_data):
    hash_library = Hashmaps(len(game_data))
    
    for game in game_data:
        # print("Game assigning: ", game)
        hash_library.assign(game, game_data[game])
    
    return hash_library
