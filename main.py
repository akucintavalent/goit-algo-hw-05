from boyer_moore_search import boyer_moore_search
from kmp_search import kmp_search
from rabin_karp_search import rabin_karp_search
from collections import defaultdict, Counter
from timeit import timeit
import re
import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ARTICLE_PATHS = ["./articles/article1.txt", "./articles/article2.txt"]
SEARCH_FUNCTIONS = [kmp_search, rabin_karp_search, boyer_moore_search]
MADE_UP_WORDS = [
    "quizzacious",
    "flibbertigibbet",
    "snollygoster",
    "gobbledygook",
    "lollygag",
]
REPEATS = 1000


def measure_search_time(search_function, text, pattern):
    return timeit(lambda: search_function(text, pattern), number=REPEATS)


def get_existing_words(text):
    words = sorted(re.findall(r"\b\w+\b", text), key=len)
    return [
        words[0],
        words[len(words) // 4],
        words[len(words) // 2],
        words[len(words) * 3 // 4],
        words[-1],
    ]


def measure_words(text, words):
    results = defaultdict(list)

    for word in words:
        algorithm_times = {}

        for search_function in SEARCH_FUNCTIONS:
            time_taken = measure_search_time(search_function, text, word)
            algorithm_times[search_function.__name__] = time_taken

        results[word] = sorted(algorithm_times.items(), key=lambda x: x[1])

    return results


def get_winner(results):
    return Counter(algorithms[0][0] for algorithms in results.values()).most_common(1)[
        0
    ][0]


def print_results(title, results):
    print(f"\n{title}:")

    for word, algorithms in results.items():
        formatted_algorithms = ", ".join(
            f"#{idx + 1} {name} ({time:.2f}s)"
            for idx, (name, time) in enumerate(algorithms)
        )
        print(f"  '{word}': {formatted_algorithms}")


def main():
    for path in ARTICLE_PATHS:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()
            existing_word_results = measure_words(text, get_existing_words(text))
            non_existing_word_results = measure_words(text, MADE_UP_WORDS)

        print(f"\nSummary for {path}:")
        print_results("Existing Words", existing_word_results)

        winner_algorithm_for_existing_words = get_winner(existing_word_results)
        print(f"\n{winner_algorithm_for_existing_words} wins for existing words.")

        print_results("Non-Existing Words", non_existing_word_results)

        winner_algorithm_for_non_existing_words = get_winner(non_existing_word_results)
        print(
            f"\n{winner_algorithm_for_non_existing_words} wins for non-existing words."
        )


if __name__ == "__main__":
    main()
