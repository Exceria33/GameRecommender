import re
from InputAndVerification import get_genre_input, get_user_input_yes_no
#from DataStructure import Hashmaps
from GameVarNames import *
from CreateLibrary import get_game_details, print_game_details, create_hash_library
from GamesGenre import game_genres, game_genre_tags
"""
Future doc strings here

Example of formats for each library type

GameLibrary Variables Contains:
{
    name: Value, 
    achievements: Value, 
    size: Value
}

game_genres:
list of game genres

game_genre_tags:
{Game Name:[list of game tags]}

"""


# Gets the user input for adding more genres
def add_more_genre():
    print("\nDo you want to further define your search by adding more Genres/Tags?")
    input = get_user_input_yes_no()
    if input == "y":
        return True
    else:
        return False


def see_genre_list(exclude_genres):
    print("\nDo you wish to see the Genre/Tag list?")
    input = get_user_input_yes_no()
    if input == "y":
        print("\n ---- Game Genres/Tags: ----\n")
        for genre in game_genres:
            if genre not in exclude_genres:
                print(genre)    


def input_to_genre(exclude_genres, list_to_input=game_genres):
    current_genre_options = []
    if len(current_genre_options) == 1:
        return current_genre_options[0]
    
    input = get_genre_input(list_to_input)
    input_length = len(input)
    
    for genre in list_to_input:
        if genre not in exclude_genres:
            if genre not in current_genre_options:
                if input == genre[:input_length].lower():
                    current_genre_options.append(genre)
    
    #  Recursive Base Case exits when there is only one selected Genre/Tag
    if len(current_genre_options) == 1:
        print("current_genre_options[0]: ", current_genre_options[0])
        return current_genre_options[0]
    
    # Prints out the current genre options for the user to see and select from
    for genre in current_genre_options:
        print(genre)
    
    # Recursive Steps repeats if there is not only one Genre/Tag in the current genre selection/options
    if len(current_genre_options) != 1:
        return input_to_genre(exclude_genres, current_genre_options)


def see_current_tag_selection(tag_list):
    print("\nDo you wish to see your current Genre/Tag selection?")
    input = get_user_input_yes_no()
    if input == "y":
        for tag in tag_list:
            print(tag)


# This will retrieve a game or a list of games based on the input genre
def get_games_by_genre(genre):
    game_by_genre_selection = []
    genre_selection = input_to_genre(genre)
    for tag in genre_selection:
        for game in game_genre_tags:
            if tag in game_genre_tags[game]:
                game_by_genre_selection.append(game)
    return game_by_genre_selection


# def find_games_details(game_names):
    
#     for game_name in game_names:
#         pass

# # This will neatly print the games in a sorted orientation of your choosing
# def print_game_list(game_list, sorting="a"):
#     current_game_selection = get_games_by_genre(game_list)
#     if sorting == "a":
#         current_game_selection.sort()
#     else:
#         current_game_selection.sort(reverse=True)
#     for game in current_game_selection:
#         print(game)

# def make_remainder_genre_list(selected_games):
#     remainder_tag_list = []
#     for game in game_genre_tags:
#         if game not in selected_games:
#             for genre in game:
#                 if genre not in remainder_tag_list:
#                     remainder_tag_list.append(genre)
#     return remainder_tag_list


def adding_genres(tags, hashed_game_genres):
    # 2. Question if the user wants to see the genre list
    see_genre_list(tags)
    # 3. Get the input from the user for the genre searching then add it to the selected tags
    genre_input = input_to_genre(tags, hashed_game_genres)
    tags.append(genre_input)
    print(f"Added {genre_input} to your Genre/Tag selection")
    # 4. Offer to add more genres
    more_input = add_more_genre()
    if more_input:
        return adding_genres(tags)


def search_games(save_game, tags):
    for game in game_genre_tags:
        if len(set(game_genre_tags[game]) & set(tags)) == len(tags):
            save_game.append(game)
    
    for stuff in save_game:
        print(stuff)

# As the function name suggests, this will greet the user on the start of the program
def greeting():
    print("Welcome to the Game Recommender Program\nThis program will help you find a game based on Genre/Tag of your choosing")


# This will function as the main function with calls to other functions
def recommended_game():
    # Create the hashmap library of all the games and their data
    game_genre_hashed_library = create_hash_library(game_genre_tags)
    game_details_hashed_library = create_hash_library(get_game_details())
    
    
    
    def program_main_loop():
        selected_games = []
        selected_tags = []
        
        adding_genres(selected_tags, game_genre_hashed_library)
        search_games(selected_games, selected_tags)
        
        
        # just added this here to consider for later use
        # option_list = list(set(game_genres) - list(set(current_character_genres)))
        
    def restart_program():
        print("Do you wish to restart the program?\n")
        input = get_user_input_yes_no()
        if input == "y":
            restart = program_main_loop()
            return restart
        else:
            print("Thank you for using the Game Recommender Program\nNow Exiting...")
            exit()
    
    # 1. Welcome the user
    greeting()
    # 1.1 Start the main loop that can be repeated if the user wants to search other games without the welcome message every time
    program_main_loop()
    

if __name__ == "__main__":
    recommended_game()