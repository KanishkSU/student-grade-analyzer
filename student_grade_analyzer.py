"""
Student Grade Analyzer
======================
A data analysis tool that reads student marks,
computes statistics, and visualizes performance.

Libraries: pandas, matplotlib
Install  : pip install pandas matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt


# ── Sample Data ────────────────────────────────────────────────
data = {
    "Name": [
        "Alice", "Bob", "Charlie", "Diana", "Eve",
        "Frank", "Grace", "Hank", "Ivy", "Jack"
    ],
    "Math":    [88, 72, 95, 60, 78, 55, 91, 84, 67, 73],
    "Science": [76, 85, 90, 55, 82, 60, 88, 79, 70, 65],
    "English": [90, 68, 80, 72, 74, 58, 85, 77, 80, 69],
    "History": [65, 74, 88, 80, 70, 62, 79, 83, 75, 71],
}


# ── Grade Logic ────────────────────────────────────────────────
def assign_grade(avg: float) -> str:
    """Return letter grade based on average marks."""
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "F"


# ── Analysis ───────────────────────────────────────────────────
class GradeAnalyzer:
    """Handles loading, processing, and reporting student grades."""

    def __init__(self, data: dict):
        self.df = pd.DataFrame(data)
        self.subjects = ["Math", "Science", "English", "History"]
        self._process()

    def _process(self):
        """Compute averages, grades, and ranks."""
        self.df["Average"] = self.df[self.subjects].mean(axis=1).round(2)
        self.df["Grade"]   = self.df["Average"].apply(assign_grade)
        self.df["Rank"]    = self.df["Average"].rank(ascending=False).astype(int)
        self.df.sort_values("Rank", inplace=True)

    def summary(self):
        """Print a formatted summary table."""
        print("\n" + "=" * 60)
        print("         STUDENT GRADE REPORT")
        print("=" * 60)
        print(self.df[["Rank", "Name", "Average", "Grade"]].to_string(index=False))
        print("=" * 60)

    def statistics(self):
        """Print class-level statistics per subject."""
        print("\n📊 Subject-wise Statistics:")
        stats = self.df[self.subjects].agg(["mean", "max", "min"]).round(2)
        stats.index = ["Average", "Highest", "Lowest"]
        print(stats.to_string())

    def top_students(self, n: int = 3):
        """Print top N students."""
        print(f"\n🏆 Top {n} Students:")
        top = self.df.nsmallest(n, "Rank")[["Rank", "Name", "Average", "Grade"]]
        print(top.to_string(index=False))

    def plot_performance(self):
        """Bar chart of average marks per student."""
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        fig.suptitle("Student Performance Dashboard", fontsize=14, fontweight="bold")

        # Bar chart – averages
        axes[0].barh(self.df["Name"], self.df["Average"], color="steelblue")
        axes[0].set_xlabel("Average Marks")
        axes[0].set_title("Average Marks per Student")
        axes[0].axvline(self.df["Average"].mean(), color="red",
                        linestyle="--", label="Class Avg")
        axes[0].legend()

        # Pie chart – grade distribution
        grade_counts = self.df["Grade"].value_counts()
        axes[1].pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
                    startangle=140, colors=plt.cm.Pastel1.colors)
        axes[1].set_title("Grade Distribution")

        plt.tight_layout()
        plt.savefig("grade_report.png", dpi=150)
        print("\n📁 Chart saved as grade_report.png")
        plt.show()


# ── Main ───────────────────────────────────────────────────────
if __name__ == "__main__":
    analyzer = GradeAnalyzer(data)
    analyzer.summary()
    analyzer.statistics()
    analyzer.top_students(3)
    analyzer.plot_performance()
