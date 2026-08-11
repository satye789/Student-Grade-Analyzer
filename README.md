# Student Grade Analyzer

A Python project built with `pandas` to analyze student grades from a CSV dataset.

## Features
- Loads student marks from `students.csv`
- Calculates each student's average score
- Assigns a grade band such as `A`, `B`, `C`, `D`, or `F`
- Ranks students from highest to lowest average
- Displays class-level summary and subject-wise performance
- Shows grade distribution across the class

## Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the analyzer with the built-in sample data:
   ```bash
   python grade_analyzer.py
   ```

3. Use your own CSV file:
   ```bash
   python grade_analyzer.py your_students.csv
   ```

The script also exports a chart image named `student_grade_chart.png` in the project folder.

## Files
- `grade_analyzer.py` - main analysis script
- `students.csv` - sample dataset
- `requirements.txt` - required dependency
