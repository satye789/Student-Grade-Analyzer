import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path

from grade_analyzer import analyze_grades, get_summary_text


class GradeAnalyzerGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Student Grade Analyzer")
        self.root.geometry("800x600")

        self.csv_path = tk.StringVar(value=str(Path(__file__).with_name("students.csv")))

        frame = tk.Frame(root, padx=12, pady=12)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="CSV File:", font=("Arial", 10, "bold")).pack(anchor="w")

        path_row = tk.Frame(frame)
        path_row.pack(fill="x", pady=(4, 10))

        tk.Entry(path_row, textvariable=self.csv_path, width=75).pack(side="left", fill="x", expand=True)
        tk.Button(path_row, text="Browse", command=self.browse_csv, width=12).pack(side="left", padx=(8, 0))

        tk.Button(frame, text="Analyze Grades", command=self.run_analysis, bg="#4CAF50", fg="white", height=2).pack(fill="x", pady=(0, 10))

        tk.Label(frame, text="Report:", font=("Arial", 10, "bold")).pack(anchor="w")

        self.output = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=25)
        self.output.pack(fill="both", expand=True)
        self.output.insert(tk.END, "Select a CSV file and click 'Analyze Grades'.\n")

    def browse_csv(self) -> None:
        file_path = filedialog.askopenfilename(
            title="Select Student CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )
        if file_path:
            self.csv_path.set(file_path)

    def run_analysis(self) -> None:
        try:
            self.output.delete(1.0, tk.END)
            report = get_summary_text(self.csv_path.get())
            self.output.insert(tk.END, report)
        except FileNotFoundError as exc:
            messagebox.showerror("File Not Found", str(exc))
            self.output.insert(tk.END, f"Error: {exc}\n")
        except Exception as exc:
            messagebox.showerror("Analysis Error", f"Unable to analyze the file:\n{exc}")
            self.output.insert(tk.END, f"Error: {exc}\n")


def main() -> None:
    root = tk.Tk()
    app = GradeAnalyzerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
