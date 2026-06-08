import json
from model import analyze_review
from fastapi import FastAPI
app = FastAPI()
TEST_CASES = [
    ("Positive", "This laptop is blazing fast with stunning display and all day battery!"),
    ("Negative", "Terrible product. Broke after two days. Support ignored my complaints."),
    ("Mixed",    "Great camera and premium design, but software crashes and charging is slow.")
]

def show(label, review, result):
    print(f"\n{'='*55}")
    print(f"[{label}] {review}")
    print(f"{'─'*55}")
    print(json.dumps(result.model_dump(), indent=2))

def run():
    print("\nProduct Review Analyzer")
    print("─" * 55)
    choice = input("1. Run test cases\n2. Custom review\n> ").strip()

    if choice == "1":
        for label, review in TEST_CASES:
            try:
                show(label, review, analyze_review(review))
            except Exception as e:
                print(f"[ERROR] {label}: {e}")

    elif choice == "2":
        review = input("Enter review: ").strip()
        try:
            show("Custom", review, analyze_review(review))
        except Exception as e:
            print(f"[ERROR] {e}")

if __name__ == "__main__":
    run()