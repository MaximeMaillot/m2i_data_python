## Analyse de texte

import re


def text_analysis(text: str) -> tuple[int, list, list]:
    # replace punctuation with white space
    clean_text = re.sub(r"[,.;@#?!&$'\-\[\]\(\)\{\}]+\ *", " ", text)
    words = clean_text.split()
    word_dict = {}
    for word in words:
        if word.lower() in word_dict:
            word_dict[word.lower()] += 1
        else:
            word_dict[word.lower()] = 1
    sorted_word_dict = dict(
        sorted(word_dict.items(), key=lambda item: item[1], reverse=True)
    )
    sorted_word_list = list(sorted_word_dict.keys())
    index = -1
    for idx, value in enumerate(sorted_word_dict.values()):
        if value == 1:
            index = idx
            break
    return (
        len(sorted_word_list),
        sorted_word_list[:5],
        sorted_word_list[index:] if index >= 0 else [],
    )


def print_result(count_word, most_frequent_words, unique_words):
    print("--- TEXT ANALYSIS ---")
    print(f"Number of words : {count_word}")
    print(f"Most used words :\n{' | '.join(most_frequent_words)}")
    print(f"List of unique words :\n{' | '.join(unique_words)}")


print_result(
    *text_analysis(
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
    )
)


from collections import Counter


def text_analysis_with_counter(text: str) -> tuple[int, list, list]:
    clean_text = re.sub(r"[,.;@#?!&$'\-\[\]\(\)\{\}]+\ *", " ", text)
    counts = Counter(word.lower() for word in clean_text.split())

    most_frequent_words = [word for word, _ in counts.most_common(5)]
    unique_words = [word for word, count in counts.items() if count == 1]

    return len(counts), most_frequent_words, unique_words


print_result(
    *text_analysis_with_counter(
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
    )
)
