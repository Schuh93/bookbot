def get_num_words(text):
    return len(text.split())

def get_character_stats(text):
    text = text.lower()
    letter_count = {}
    for char in text:
        if char not in letter_count:
            letter_count[char] = 0
        letter_count[char] += 1
    return letter_count

def sort_on(items):
    return items["num"]

def sort_char_dict(char_dict):
    dict_list = []
    key_list = list(char_dict)
    for key in key_list:
        dict_helper = {}
        dict_helper["char"] = key
        dict_helper["num"] = char_dict[key]
        dict_list.append(dict_helper)
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list
    