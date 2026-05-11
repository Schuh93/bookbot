from models import Report
from collections import Counter


def get_num_words(text: str) -> int:
    return len(text.split())


def count_characters(text: str) -> Counter[str]:
    return Counter(text.lower())


def build_report_list(char_dict: Counter[str]) -> list[Report]:
    return [Report(name=char, num=count) for char, count in char_dict.most_common()]
