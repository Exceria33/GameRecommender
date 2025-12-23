from InputAndVerification import get_genre_input, get_user_input_yes_no, get_user_input_direction
from CreateLibrary import get_game_details, print_game_details, create_hash_library
from GamesGenre import game_genres, genre_per_games, games_per_genre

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

# Create the hashmap library of all the games and their data
game_per_genre_hashed_library = create_hash_library(games_per_genre)
genre_per_games_hashed_library = create_hash_library(genre_per_games)
game_details_hashed_library = create_hash_library(get_game_details())

# Control libraries
selected_games = []
selected_tags = []
available_tags = []

def question_see_genre_list():
    print("\nDo you wish to see the available Genre/Tag list?")
    input = get_user_input_yes_no()
    if input == "y":
        return see_genre_list()

def see_genre_list(from_path=False):
    print("\n ---- Game Genres/Tags: ----\n")
    if len(selected_games) > 0:
        update_available_tags()
        for tag in available_tags:
            print(tag)
    else:
        for genre in game_genres:
            if genre not in selected_tags:
                print(genre)
    if from_path == False:
        return adding_genres()
    else:
        return decide_path()

def update_available_tags():
    curr_games_genre = []
    for game in selected_games:
        if curr_games_genre is None:
            curr_games_genre = genre_per_games_hashed_library[game]
        else:
            curr_games_genre = set(
                genre_per_games_hashed_library.retrieve[game].get_value() + curr_games_genre
            )
    available_tags = curr_games_genre
    return available_tags

def adding_genres():
    # 3. Get the input from the user for the genre searching then add it to the selected tags
    if len(available_tags) < 1:
        genre_input = input_to_genre(game_genres)
    else:
        print(available_tags)
        genre_input = input_to_genre(available_tags)
    selected_tags.append(genre_input)
    print(f"Added -{genre_input}- to your Genre/Tag selection")
    update_search_games()
    print("Game List for your current Genre/Tags selection has been updated..")
    # 4. Offer to add more genres
    print("\nDo you want to add more Genres/Tags?")
    more_input = get_user_input_yes_no()
    if more_input == "y":
        return adding_genres()
    else:
        return decide_path()


def update_search_games():
    selected_games.clear()
    games_to_check = []
    for genre in selected_tags:
        genre_node = game_per_genre_hashed_library.retrieve(genre)
        genre_game_list = genre_node.get_value()
        if games_to_check is None or len(games_to_check) < 1:
            games_to_check = genre_game_list
        else:
            games_to_check = set(genre_game_list) & set(games_to_check)

    for game in games_to_check:
        selected_games.append(game)


def input_to_genre(list_to_input=game_genres):
    current_genre_options = []
    if len(current_genre_options) == 1:
        return current_genre_options[0]

    input = get_genre_input(list_to_input)
    input_length = len(input)

    for genre in list_to_input:
        if genre not in selected_tags:
            if genre not in current_genre_options:
                if input == genre[:input_length].lower():
                    current_genre_options.append(genre)

    #  Recursive Base Case exits when there is only one selected Genre/Tag
    if len(current_genre_options) == 1:
        return current_genre_options[0]

    # Prints out the current genre options for the user to see and select from
    for genre in current_genre_options:
        print(genre)

    # Recursive Steps repeats if there is not only one Genre/Tag in the current genre selection/options
    if len(current_genre_options) != 1:
        return input_to_genre(current_genre_options)


def see_current_tag_selection(selected_tags):
    print("\nDo you wish to see your current Genre/Tag selection?")
    input = get_user_input_yes_no()
    if input == "y":
        for tag in selected_tags:
            print(tag)


# This will retrieve a game or a list of games based on the input genre
def print_selected_game_details(testing=False):
    print("\n+++++++++++++++++++++++++++++++++")
    print("Here are your Recommended games: ")
    print("+++++++++++++++++++++++++++++++++\n")

    for game in selected_games:
        # print("searching for: ", game)
        game_node = game_details_hashed_library.retrieve(game)
        game_details = game_node.get_value()
        game_name = game_details["Name"]
        game_achievements = game_details["Achievements"]
        game_size = game_details["Size"]

        print("Game Name: ", game_name)
        print("Game Achievements: ", game_achievements)
        print("Game Size: ", game_size, "\n")

    print("+++++++++++++++++++++++++++++++++")
    if testing == False:
        return decide_path()


def decide_path():
    print("\nHow do you wish to proceed?\nChoose between the following:")
    print("(1) - See your current selected Genre/Tags")
    print("(2) - Add more genre options to your search")
    print("(3) - Show games for your selected Genre/Tags")
    print("(4) - Search for another game")
    print("(5) - Exit the app")
    get_direction = int(get_user_input_direction())
    match get_direction:
        case 1:
            return see_genre_list(True)
        case 2:
            return adding_genres()
        case 3:
            return print_selected_game_details()
        case 4:
            selected_games.clear()
            selected_tags.clear()
            available_tags.clear()
            return recommended_game()
        case 5:
            print("Thank you for using the Game Recommender Program\nNow Exiting...")
            return exit()


# This will greet the user on the start of the program
def greeting():
    print("Welcome to the Game Recommender Program\nThis program will guide you to find a game based on the Genre or Tags of your choosing")


# This will function as the main function with calls to other functions
def recommended_game(new_run=True):

    # This function is a repeatable main without the greeting
    def program_main_loop():
        # 2. Question if the user wants to see the genre list
        question_see_genre_list()
        adding_genres()

    if new_run == True:
        # 1. Welcome the user
        greeting()
        question_see_genre_list()
        adding_genres()
        # 1.1 Start the main loop that can be repeated if the user wants to search other games without the welcome message every time

    else:
        program_main_loop()


def testing():
    genre_keys = games_per_genre.keys()
    for genre in genre_keys:
        print("\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
        print("---checking games for genre: ", genre)
        print("<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<\n")
        selected_tags.append(genre)
        update_search_games()
        print_selected_game_details(True)
        selected_tags.clear()
        selected_games.clear()


if __name__ == "__main__":
    # testing()
    recommended_game(True)
