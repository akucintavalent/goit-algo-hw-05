from boyer_moore_search import boyer_moore_search
from kmp_search import kmp_search
from rabin_karp_search import rabin_karp_search
import random
import re
from timeit import timeit
from collections import defaultdict, Counter

article_paths = ["./articles/article1.txt", "./articles/article2.txt"]
search_functions = [kmp_search, rabin_karp_search, boyer_moore_search]
made_up_words = [
    "quizzacious",
    "flibbertigibbet",
    "snollygoster",
    "gobbledygook",
    "lollygag",
]


def measure_search_time(search_function, text, pattern):
    return timeit(lambda: search_function(text, pattern), number=1000)


def main():
    for path in article_paths:
        existing_word_results = defaultdict(list)
        non_existing_word_results = defaultdict(list)

        with open(path, "r", encoding="utf-8") as file:
            text = file.read()
            words = sorted(re.findall(r"\b\w+\b", text), key=len)

            for word in [
                words[0],
                words[len(words) // 4],
                words[len(words) // 2],
                words[len(words) * 3 // 4],
                words[-1],
            ]:
                algorithm_times = {}

                for search_function in search_functions:
                    time_taken = measure_search_time(search_function, text, word)

                    algorithm_times[search_function.__name__] = time_taken

                sorted_algorithms = sorted(algorithm_times.items(), key=lambda x: x[1])

                existing_word_results[word] = sorted_algorithms

            for word in made_up_words:
                algorithm_times = {}

                for search_function in search_functions:
                    time_taken = measure_search_time(search_function, text, word)

                    algorithm_times[search_function.__name__] = time_taken

                sorted_algorithms = sorted(algorithm_times.items(), key=lambda x: x[1])

                non_existing_word_results[word] = sorted_algorithms

        print(f"\nSummary for {path}:")
        print("\nExisting Words:")
        for word, algorithms in existing_word_results.items():
            print(
                f"  '{word}': {', '.join([f'#{idx + 1} {name} ({time:.2f}s)' for idx, (name, time) in enumerate(algorithms)])}"
            )

        winner_algorithm_for_existing_words = Counter(
            [algorithms[0][0] for algorithms in existing_word_results.values()]
        ).most_common(1)[0][0]
        print(f"\n{winner_algorithm_for_existing_words} wins for existing words.")

        print("\nNon-Existing Words:")
        for word, algorithms in non_existing_word_results.items():
            print(
                f"  '{word}': {', '.join([f'#{idx + 1} {name} ({time:.2f}s)' for idx, (name, time) in enumerate(algorithms)])}"
            )

        winner_algorithm_for_non_existing_words = Counter(
            [algorithms[0][0] for algorithms in non_existing_word_results.values()]
        ).most_common(1)[0][0]
        print(
            f"\n{winner_algorithm_for_non_existing_words} wins for non-existing words."
        )


if __name__ == "__main__":
    main()
