from InputAndVerification import get_genre_input, get_user_input_yes_no, get_user_input_direction
from CreateLibrary import get_game_details, print_game_details, create_hash_library
from GamesGenre import game_genres, genre_per_games, games_per_genre

"""CLI driver for the Game Recommender Program.

This module wires interactive prompts and the in-memory game libraries to provide
a simple command-line flow to select genres/tags and show matching games.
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
    user_input = get_user_input_yes_no()
    if user_input == "y":
        return see_genre_list()

def see_genre_list(from_path=False):
    """Display available genres/tags (filtered by selected games) and continue the dialog flow.

    Args:
        from_path (bool): If True, return to the main decision path instead of continuing to add genres.

    Returns:
        Any: Flow control return value from subsequent helper (depends on interactive flow).
    """
    print("\n ---- Game Genres/Tags: ----\n")
    global available_tags
    if len(selected_games) > 0:
        available_tags = update_available_tags()
        for tag in available_tags:
            print(tag)
    else:
        for genre in game_genres:
            if genre not in selected_tags:
                print(genre)
    if not from_path:
        return adding_genres()
    else:
        return decide_path()

def update_available_tags():    
    """Compute and return the set/list of tags available for current selected games.

    Returns:
        list or set: Collection of tags available for the current `selected_games`.
    """
    curr_games_genre = []
    for game in selected_games:
        if len(curr_games_genre) < 1:
            curr_games_genre = genre_per_games_hashed_library.retrieve(game)
        else:
            curr_games_genre = set(
                genre_per_games_hashed_library.retrieve(game) + curr_games_genre
            )
    return list(curr_games_genre)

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
        genre_game_list = game_per_genre_hashed_library.retrieve(genre)
        if genre_game_list is None:
            continue
        if games_to_check is None or len(games_to_check) < 1:
            games_to_check = genre_game_list
        else:
            games_to_check = set(genre_game_list) & set(games_to_check)
    
    for game in games_to_check:
        selected_games.append(game)


def input_to_genre(list_to_input=game_genres):
    """Interactively narrow down a genre from `list_to_input` and return the selected genre."""
    current_genre_options = []
    user_input = get_genre_input(list_to_input)
    input_length = len(user_input)

    for genre in list_to_input:
        if genre not in selected_tags:
            if genre not in current_genre_options:
                if user_input == genre[:input_length].lower():
                    current_genre_options.append(genre)

    #  Recursive Base Case exits when there is only one selected Genre/Tag
    if len(current_genre_options) == 1:
        return current_genre_options[0]

    # Prints out the current genre options for the user to see and select from
    count = 1
    for genre in current_genre_options:
        print("\nPossible Genre/Tag option: ")
        print(f"{count} - {genre}")
        count += 1

    print("\nPlease refine your Genre/Tag selection further by entering more letters...")
    print("or enter the number corresponding to the Genre/Tag you wish to select.")

    number_options = []
    for i in range(1, len(current_genre_options) + 1):
        number_options.append(str(i))

    user_number_input = input("\nEnter number or more letters:\n")

    if user_number_input in number_options:
        selected_index = int(user_number_input) - 1
        return current_genre_options[selected_index]

    # Recursive Steps repeats if there is not only one Genre/Tag in the current genre selection/options
    if len(current_genre_options) != 1:
        return input_to_genre(current_genre_options)


def see_current_tag_selection(selected_tags):
    print("\nDo you wish to see your current Genre/Tag selection?")
    user_input = get_user_input_yes_no()
    if user_input == "y":
        for tag in selected_tags:
            print(tag)


# This will retrieve a game or a list of games based on the input genre
def print_selected_game_details(testing=False):
    """Print details for selected games; in testing mode it will not continue the interactive loop.

    Args:
        testing (bool): If True, suppress interactive continuation and return after printing.
    """
    print("\n+++++++++++++++++++++++++++++++++")
    print("Here are your Recommended games: ")
    print("+++++++++++++++++++++++++++++++++\n")
    
    for game in selected_games:
        game_details = game_details_hashed_library.retrieve(game)
        if game_details is None:
            print("No details found for game: ", game)
            continue
        game_name = game_details.get("Name")
        game_achievements = game_details.get("Achievements")
        game_size = game_details.get("Size")
        
        print("Game Name: ", game_name)
        print("Game Achievements: ", game_achievements)
        print("Game Size: ", game_size, "\n")
        
    print("+++++++++++++++++++++++++++++++++")
    if testing == False:
        return decide_path()


def decide_path():
    print("\nHow do you wish to proceed?\nChoose between the following:")
    print("(1) - See the available Genre/Tags List")
    print("(2) - See your current selected Genre/Tags")
    print("(3) - Add more genre options to your search")
    print("(4) - Show games for your selected Genre/Tags")
    print("(5) - Search for another game")
    print("(6) - Exit the app")
    get_direction = get_user_input_direction()
    match get_direction:
        case 1:
            return see_genre_list(True)
        case 2:
            return see_current_tag_selection(selected_tags)
        case 3:
            return adding_genres()
        case 4:
            return print_selected_game_details()
        case 5:
            selected_games.clear()
            selected_tags.clear()
            available_tags.clear()
            return recommended_game()
        case 6:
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
    """Smoke-test listing: iterate through genres, perform a search and print results to verify no exceptions.

    This is primarily a smoke test used by unit tests to ensure the interactive flow
    can perform lookups end-to-end without raising exceptions.
    """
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
