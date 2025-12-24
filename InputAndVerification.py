"""Interactive input helpers for the recommender CLI.

Functions:
- get_genre_input(genre_list): prompt user for partial genre input and return the typed string when it matches.
- get_user_input_yes_no(): prompt and return 'y' or 'n'.
- get_user_input_direction(): prompt and return a string '1'..'5' corresponding to menu choice.
"""

def get_genre_input(genre_list):
    """Prompt the user to type one or more letters of a genre and return the typed string when it matches an option."""
    ch_options = []
    user_input = input(f"\nPlease enter one or more letters for a game Genre/Tag you are looking for:\n").lower()
    ch_length = len(user_input)
    
    for genre in genre_list:
        if user_input == genre[:ch_length].lower():
            return user_input
        ch_options.append(genre[:ch_length].lower())
    
    if user_input not in ch_options:
        print("Sorry there is no Genre/Tag that begins with: ", user_input)
        return get_genre_input(genre_list)

def get_user_input_yes_no():
    """Prompt for a 'y' or 'n' answer and return the validated lowercase character.

    Returns:
        str: 'y' or 'n' depending on user input.
    """
    options = ["y", "n"]
    question_user_input = input("\n('y'/'n')\n").lower()
    if question_user_input in options:
        return question_user_input
    else:
        print("Sorry that was an invalid input...")
        return get_user_input_yes_no()


def get_user_input_direction():
    options = [1, 2, 3, 4, 5, 6]
    
    try:
        direction_user_input = int(input("\nEnter: (1 - 6)\n"))
        if direction_user_input in options:
            return direction_user_input
    except ValueError:
        print("Sorry that was an invalid input...")
        return get_user_input_direction()
