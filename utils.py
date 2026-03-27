import csv
import os

def log_result(text, result):
    file_exists = os.path.isfile("logs.csv")

    with open("logs.csv", "a", newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["text", "risk", "confidence"])

        writer.writerow([text, result["risk_score"], result["confidence"]])