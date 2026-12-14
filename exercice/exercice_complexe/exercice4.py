def get_words_struct(words: list[str]) -> dict:
    words_struct = {}
    for word in words:
        words_struct[word] = {}
        for letter in word:
            if letter in words_struct[word]:
                words_struct[word][letter] += 1
            else:
                words_struct[word][letter] = 1
    return words_struct


def get_anagrams_group(words: list, words_struct: dict) -> list:
    anagram_groups = []
    skip_index = []
    for i in range(len(words)):
        if i in skip_index:
            continue
        anagram_words = []
        for j in range(i + 1, len(words)):
            if j in skip_index:
                continue
            if words_struct[words[i]] == words_struct[words[j]]:
                skip_index.append(j)
                if len(anagram_words) == 0:
                    anagram_words.append(words[i])
                    anagram_words.append(words[j])
                else:
                    anagram_words.append(words[j])
        if len(anagram_words) > 0:
            anagram_groups.append(anagram_words)
    return anagram_groups


def check_anagram(words: list[str]) -> list:
    words_struct = get_words_struct(words)
    return get_anagrams_group(words, words_struct)


def main():
    print(
        check_anagram(["coucou", "oucouc", "salut", "cocouu", "test", "1234", "4321"])
    )
    print(check_anagram(["couou", "oucouc", "salut", "ccouu", "test", "12345", "4321"]))


if __name__ == "__main__":
    main()
