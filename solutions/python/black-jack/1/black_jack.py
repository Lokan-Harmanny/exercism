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
    else:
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
    else:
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

    if 'A' in card_one or 'A' in card_two:
        return 1
    elif total > 10:
        return 1
    else:
        return 11


def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """

    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)
    
    if 'A' in card_one and card_two_value == 10:
        return True
    if 'A' in card_two and card_one_value == 10:
        return True
    else:
        return False


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    one_has_ace = 'A' in card_one
    two_has_ace = 'A' in card_two
    
    if one_has_ace and not two_has_ace:
        return False
    elif value_of_card(card_one) == value_of_card(card_two):
        return True
    else:
        return False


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
    else:
        return False