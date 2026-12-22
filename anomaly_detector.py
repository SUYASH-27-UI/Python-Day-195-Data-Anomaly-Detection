
import csv
import math

INPUT_FILE = "sales_data.csv"
OUTPUT_FILE = "anomaly_report.csv"
THRESHOLD = 2.0


def load_data():
    records = []

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                sales = float(row["sales"])

                if not math.isfinite(sales):
                    raise ValueError("Invalid numeric value")

                records.append({
                    "date": row["date"],
                    "sales": sales
                })

            except (ValueError, KeyError):
                print("Skipping invalid row:", row)

    return records


def detect_anomalies(records):
    values = [item["sales"] for item in records]

    if len(values) < 2:
        print("At least two valid records are required.")
        return []

    mean = sum(values) / len(values)

    variance = sum(
        (value - mean) ** 2 for value in values
    ) / len(values)

    std_dev = math.sqrt(variance)

    anomalies = []

    for item in records:
        if std_dev == 0:
            z_score = 0
        else:
            z_score = (item["sales"] - mean) / std_dev

        status = (
            "ANOMALY"
            if abs(z_score) > THRESHOLD
            else "NORMAL"
        )

        if status == "ANOMALY":
            anomalies.append({
                "date": item["date"],
                "sales": item["sales"],
                "z_score": round(z_score, 2),
                "status": status
            })

    return anomalies


def save_report(anomalies):
    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Date", "Sales", "Z-Score", "Status"
        ])

        for item in anomalies:
            writer.writerow([
                item["date"],
                item["sales"],
                item["z_score"],
                item["status"]
            ])


def main():
    records = load_data()

    if not records:
        print("No valid sales records found.")
        return

    anomalies = detect_anomalies(records)

    print("\nDATA ANOMALY DETECTION REPORT")
    print("-" * 40)
    print("Total records:", len(records))
    print("Anomalies detected:", len(anomalies))

    for item in anomalies:
        print(
            f"{item['date']} | Sales: {item['sales']} "
            f"| Z-Score: {item['z_score']}"
        )

    save_report(anomalies)
    print("\nReport saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
