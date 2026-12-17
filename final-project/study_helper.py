"""Final Project: AI Study Helper — complete the TODOs."""
import csv, json, os, datetime

def load_topics(path="topics.json"):
    try:
        return json.load(open(path))
    except FileNotFoundError:
        print("topics.json not found."); return []

def explain(topic):
    # TODO: call your AI API (see Module 6 lab) to explain the topic.
    # Use os.environ["AI_API_KEY"]; never hard-code the key.
    return f"Review the lesson on {topic}, then try again."

def main():
    topics = load_topics()
    score = 0
    for item in topics:
        answer = input(item["question"] + " ").strip().lower()
        if answer == item["answer"].lower():
            print("Correct!"); score += 1
        else:
            print("Not yet.", explain(item["topic"]))
    print(f"Score: {score}/{len(topics)}")
    # TODO: append date + score to results.csv
    with open("results.csv", "a", newline="") as f:
        csv.writer(f).writerow([datetime.date.today(), score, len(topics)])

if __name__ == "__main__":
    main()
