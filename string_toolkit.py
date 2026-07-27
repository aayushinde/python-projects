"""
String Toolkit
---------------
A small CLI tool that analyzes a piece of text using core Python
string methods: strip, split, join, replace, count, casing, and slicing.

Day: String Methods
"""


def clean_text(text: str) -> str:
    """Remove leading/trailing whitespace and collapse internal spaces."""
    return " ".join(text.strip().split())


def analyze_text(text: str) -> dict:
    """Return a dictionary of stats about the given text."""
    cleaned = clean_text(text)
    words = cleaned.split()

    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for char in cleaned if char in vowels)

    return {
        "original_length": len(text),
        "cleaned_length": len(cleaned),
        "word_count": len(words),
        "vowel_count": vowel_count,
        "uppercase_version": cleaned.upper(),
        "lowercase_version": cleaned.lower(),
        "title_case_version": cleaned.title(),
        "reversed_text": cleaned[::-1],
        "starts_with_vowel": cleaned[:1].lower() in "aeiou" if cleaned else False,
        "contains_python": "python" in cleaned.lower(),
        "no_spaces_version": cleaned.replace(" ", ""),
        "is_palindrome": cleaned.lower().replace(" ", "") == cleaned.lower().replace(" ", "")[::-1],
    }


def print_report(stats: dict) -> None:
    """Pretty-print the analysis results."""
    print("\n----- STRING ANALYSIS REPORT -----")
    for key, value in stats.items():
        label = key.replace("_", " ").title()
        print(f"{label:<22}: {value}")
    print("-----------------------------------\n")


def main():
    print("=== String Toolkit ===")
    text = input("Enter a sentence or paragraph: ")

    if not text.strip():
        print("You didn't enter anything. Try again.")
        return

    stats = analyze_text(text)
    print_report(stats)


if __name__ == "__main__":
    main()