import pandas as pd


def parse_number(value: str):
    num = float(value)
    if not (0 <= num <= 100):
        raise ValueError("Marks and attendance must be between 0 and 100.")
    return int(num) if num.is_integer() and "." not in value else num


def main():
    n = int(input().strip())
    if n < 0:
        raise ValueError("n must be non-negative.")

    records = []
    for _ in range(n):
        parts = input().strip().split()
        if len(parts) != 3:
            raise ValueError("Each line must contain: name marks attendance")
        name = parts[0]
        marks = parse_number(parts[1])
        attendance = parse_number(parts[2])
        records.append({"Name": name, "Marks": marks, "Attendance": attendance})

    df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

    if eligible.empty:
        print("No Eligible Students")
    else:
        eligible = eligible.sort_values(
            by=["Marks", "Name"], ascending=[False, True]
        ).reset_index(drop=True)
        print(eligible.to_string(index=False))
        print(f"Total Eligible Students: {len(eligible)}")


if __name__ == "__main__":
    main()
