import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def grade_band(score: float) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def analyze_grades(csv_path: str = "students.csv") -> pd.DataFrame:
    csv_file = Path(csv_path)
    if not csv_file.exists():
        raise FileNotFoundError(f"The CSV file '{csv_file}' was not found.")

    df = pd.read_csv(csv_file)
    score_columns = ["Math", "Science", "English", "History"]
    df["Average Score"] = df[score_columns].mean(axis=1)
    df["Grade"] = df["Average Score"].apply(grade_band)

    summary = df[["Student Name", "Average Score", "Grade"]].sort_values("Average Score", ascending=False)
    summary = summary.reset_index(drop=True)
    summary["Rank"] = range(1, len(summary) + 1)

    overall_average = df["Average Score"].mean()
    highest_student = summary.iloc[0]
    lowest_student = summary.iloc[-1]

    pass_count = int((summary["Average Score"] >= 75).sum())
    fail_count = int((summary["Average Score"] < 75).sum())

    subject_summary = df[score_columns].mean().sort_values(ascending=False)
    best_subject = subject_summary.idxmax()
    weakest_subject = subject_summary.idxmin()

    print("\n=== Student Grade Analyzer ===")
    print("\nRanked Students:")
    print(summary[["Rank", "Student Name", "Average Score", "Grade"]].head(5).to_string(index=False))

    print("\nOverall Statistics:")
    print(f"Average class score: {overall_average:.2f}")
    print(f"Highest average: {highest_student['Student Name']} ({highest_student['Average Score']:.2f})")
    print(f"Lowest average: {lowest_student['Student Name']} ({lowest_student['Average Score']:.2f})")
    print(f"Students passed (>= 75): {pass_count}")
    print(f"Students failed (< 75): {fail_count}")
    print(f"Best performing subject: {best_subject} ({subject_summary[best_subject]:.2f})")
    print(f"Weakest subject: {weakest_subject} ({subject_summary[weakest_subject]:.2f})")

    print("\nSubject-wise Average:")
    print(subject_summary.round(2).to_string())

    print("\nGrade Distribution:")
    print(df["Grade"].value_counts().sort_index().to_string())

    chart_path = Path(__file__).with_name("student_grade_chart.png")
    plt.figure(figsize=(10, 5))
    plt.bar(summary["Student Name"], summary["Average Score"], color="steelblue")
    plt.title("Student Average Scores")
    plt.xlabel("Student Name")
    plt.ylabel("Average Score")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    print(f"\nChart exported to: {chart_path}")

    return summary


def get_summary_text(csv_path: str = "students.csv") -> str:
    import io
    from contextlib import redirect_stdout

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        analyze_grades(csv_path)
    return buffer.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze student grades from a CSV file.")
    parser.add_argument(
        "csv_path",
        nargs="?",
        default=str(Path(__file__).with_name("students.csv")),
        help="Path to the CSV file containing student scores. Defaults to students.csv.",
    )
    args = parser.parse_args()

    try:
        analyze_grades(args.csv_path)
    except FileNotFoundError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
