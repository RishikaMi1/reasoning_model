
import csv
import re

EXPECTED = {
    1: ["391"],
    2: ["9"],
    3: ["yes"],
    4: ["60 km/h", "60 km per hour"],
    5: ["1", "one"]
}


def clean_response(text):
    text = text.replace("<|im_start|>", "")
    text = text.replace("<|im_end|>", "")
    text = text.replace("<|im_sep|>", "")
    text = text.replace("</think>", "")
    text = text.replace("<think>", "")
    return text.strip()


def extract_final_answer(text):

    text = clean_response(text)

    # Prefer the content after </think>
    if "</think>" in text:
        text = text.split("</think>")[-1]

    # Look for an explicit answer marker
    match = re.search(
        r"(?:final answer|answer)\s*[:\-]\s*(.+)",
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return text


def check_answer(question_id, response):

    answer = extract_final_answer(response).lower()

    if question_id == 1:
        return bool(re.search(r"\b391\b", answer))

    if question_id == 2:
        return bool(re.search(r"\b9\b", answer))

    if question_id == 3:
        return bool(re.search(r"\byes\b", answer))

    if question_id == 4:
        return bool(
            re.search(r"\b60\s*(?:km/h|km per hour)\b", answer)
        )

    if question_id == 5:
        return bool(re.search(r"\b(?:1|one)\b", answer))


def evaluate():

    with open(
        "results.csv",
        "r",
        encoding="utf-8"
    ) as file:

        rows = list(csv.DictReader(file))

    correct = 0

    for i, row in enumerate(rows, start=1):

        response = row["answer"]
        final_answer = extract_final_answer(response)

        passed = check_answer(i, response)

        if passed:
            correct += 1

        print(f"\nQuestion {i}: {'PASS' if passed else 'FAIL'}")
        print(f"Extracted answer: {final_answer[:200]}")

    print("\n" + "=" * 40)
    print(f"Score: {correct}/{len(rows)}")
    print(f"Accuracy: {correct / len(rows) * 100:.1f}%")
    print("=" * 40)


if __name__ == "__main__":
    evaluate()
