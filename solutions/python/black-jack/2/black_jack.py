"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""

def value_of_card(card):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.
    """

    if 'J' in card or 'Q' in card or 'K' in card:
        return 10
    elif 'A' in card:
        return 1
    return int(card)


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand. 
        card_two (str): Second card dealt in the hand.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """

    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)
    
    if card_one_value > card_two_value:
        return card_one
    elif card_one_value == card_two_value:
        return (card_one, card_two)
    return card_two


def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """

    total = value_of_card(card_one) + value_of_card(card_two)

    if 'A' in (card_one, card_two) or total > 10:
        return 1
    return 11


def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """

    total = value_of_card(card_one) + value_of_card(card_two)
    
    if 'A' in (card_one, card_two) and (total -1) == 10:
        return True
    return False


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    one_is_ace = 'A' in card_one
    two_is_ace = 'A' in card_two
    hand_has_one_ace = (one_is_ace or two_is_ace) and not (one_is_ace and two_is_ace)
    cards_are_of_equal_value = value_of_card(card_one) == value_of_card(card_two)
    
    if not cards_are_of_equal_value or hand_has_one_ace:
        return False
    return True

def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """

    total = value_of_card(card_one) + value_of_card(card_two)

    if 8 < total < 12:
        return True
    return False