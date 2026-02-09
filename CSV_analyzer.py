import sys
import pandas as pd

try:
    # ===== FILE INPUT =====
    if len(sys.argv) == 2:
        filename = sys.argv[1]
    elif len(sys.argv) > 2:
        print("Too many arguments provided. Please provide only the CSV file name.")
        sys.exit(1)


    else:
        filename = input("Enter the CSV file name (with .csv extension): ")

    df = pd.read_csv(filename)

    # ===== CLEANING =====
    df["attendance"] = df["attendance"].str.strip().str.lower()
    df["feedback_score"] = pd.to_numeric(df["feedback_score"], errors="coerce")
    df = df.dropna()

    # ===== ANALYSIS =====
    branch_feedback = df.groupby("branch")["feedback_score"].mean()
    best_branch = branch_feedback.idxmax()
    best_branch_score = branch_feedback.max()

    total_registered = len(df)
    total_participation = len(df[df['attendance'] == 'yes'])
    attendance_rate = (total_participation / total_registered) * 100
    average_feedback = df['feedback_score'].mean()

    branch_distribution = df["branch"].value_counts()
    year_distribution = df["year"].value_counts()
    attendance_counts = df["attendance"].value_counts()

    # ===== BUILD REPORT TEXT =====
    report = f"""
===== EVENT SUMMARY =====

Total Participants : {total_registered}
Attendance Rate    : {attendance_rate:.2f}%
Average Feedback   : {average_feedback:.2f} / 5

===== ATTENDANCE BREAKDOWN =====
"""

    for status, count in attendance_counts.items():
        report += f"{status.upper():<10}: {count}\n"

    report += "\n===== PARTICIPANTS PER BRANCH =====\n"
    for branch, count in branch_distribution.items():
        report += f"{branch:<5}: {count}\n"

    report += "\n===== PARTICIPANTS PER YEAR =====\n"
    for year, count in year_distribution.items():
        report += f"Year {year}: {count}\n"

    report += "\n===== BEST FEEDBACK BRANCH =====\n"
    report += f"{best_branch} ({best_branch_score:.2f} avg feedback)\n"

    # ===== SAVE REPORT FILE =====
    with open("event_report.txt", "a+") as f:
        f.write(report)

    # ===== PRINT OUTPUT =====
    print(report)
    print("Report saved to event_report.txt")

# ===== ERROR HANDLING =====
except FileNotFoundError:
    print("File not found. Please check the file name and try again.")

except pd.errors.EmptyDataError:
    print("The file is empty. Please provide a valid CSV file.")

except Exception as e:
    print("Error occurred:", e)
    print("Usage format:")
    print("python3 CSV_analyzer.py <CSV file name>")
