import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog",
    "This python mini-code project is created by Aayush",
    "Practice every day and you will become a great developer",
    "GitHub is where developers build and share their projects",
    "Consistency is the key to mastering any skill in life"
]

def calculate_wpm(start_time, end_time, typed):
    elapsed = end_time - start_time
    words = len(typed.split())
    wpm = (words / elapsed) * 60
    return round(wpm, 2)

def calculate_accuracy(original, typed):
    original_words = original.split()
    typed_words = typed.split()
    correct = sum(1 for a, b in zip(original_words, typed_words) if a == b)
    accuracy = (correct / len(original_words)) * 100
    return round(accuracy, 2)

def run_test():
    print("\n=== Typing Speed Test ===")
    print("Type the sentence below as fast and accurately as you can.")
    print("Press Enter when done.\n")

    sentence = random.choice(sentences)
    print(f">>> {sentence}\n")
    input("Press Enter to start...")

    print("\nGO!\n")
    start = time.time()
    typed = input()
    end = time.time()

    wpm = calculate_wpm(start, end, typed)
    accuracy = calculate_accuracy(sentence, typed)

    print(f"\n--- Results ---")
    print(f"WPM      : {wpm}")
    print(f"Accuracy : {accuracy}%")
    print(f"Time     : {round(end - start, 2)} seconds")

    if accuracy == 100:
        print("Perfect accuracy!")
    elif accuracy >= 80:
        print("Good job, keep practicing!")
    else:
        print("Focus on accuracy first, speed comes later.")

run_test()
