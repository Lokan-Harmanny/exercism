"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word):
    """Take the given word and add the 'un' prefix.

    Parameters:
        word (str): The root word.

    Returns:
        str: Root word prepended with 'un'.
    """

    return 'un' + word


def make_word_groups(vocab_words: str):
    """Transform a list containing a prefix and words.

    Parameters:
        vocab_words (list[str]): Vocabulary words with prefix at first index.

    Returns:
        str: Prefix followed by vocabulary words with prefix applied.
    """

    join_string = ' :: ' + vocab_words[0]

    return join_string.join(vocab_words)


def remove_suffix_ness(word: str):
    """Remove the suffix from the word while keeping spelling in mind.

    Parameters:
        word (str): Word to remove suffix from.

    Returns:
        str: Word with suffix removed & spelling adjusted.

    Examples:
        >>> remove_suffix_ness('heaviness')
        'heavy'

        >>> remove_suffix_ness('sadness')
        'sad'

    """

    new_word = word.removesuffix('ness')

    if new_word.endswith('i'):
        return new_word.removesuffix('i') + 'y'
    return new_word


def adjective_to_verb(sentence: str, index):
    """Change the adjective within the sentence to a verb.

    Parameters:
        sentence (str): The word used in a sentence as an adjective.
        index (int): Index of the adjective to remove and transform.

    Returns:
        str: The extracted adjective in verb form.
    """
    stripped_sentence = sentence.strip('.')
    requested_word = stripped_sentence.split(' ')[index]

    return requested_word + 'en'
