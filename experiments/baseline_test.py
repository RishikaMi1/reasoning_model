from mlx_lm import load, generate
import time 
import csv

model_name = "mlx-community/Qwen3-0.6B-4bit"
model, tokenizer = load(model_name)

questions = [
    "What is 17 multiplied by 23?",

    "A farmer has 17 sheep. All but 9 run away. "
    "How many sheep remain?",

    "If all A are B, and all B are C, "
    "does it follow that all A are C?",

    "A train travels 120 km in 2 hours. "
    "What is its average speed?",

    "There are three boxes. One contains only apples, "
    "one only oranges, and one both. All labels are wrong. "
    "What is the minimum number of fruits you must pick "
    "to identify all boxes?"
]

results = []

for i, question in enumerate(questions):
    messages = [
        {
            "role":"user",
            "content": question
        }
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize = False,
    )

    start = time.time()

    response = generate(
        model,
        tokenizer,
        prompt = prompt,
        verbose = False,
        max_tokens = 512
    )

    elapsed = time.time() - start

    results.append({
        "question": question,
        "answer": response,
        "time": elapsed
    })

    print(f"Question {i+1}: {question}")
    print(f"Answer: {response}")
    print(f"Time taken: {elapsed:.4f} seconds\n")

with open("results.csv", "w", newline="") as csvfile:
    fieldnames = ["question", "answer", "time"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    for result in results:
        writer.writerow(result)

print("baseline test completed. results saved.")