import os
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "tasks.csv"
CHARTS_DIR = "charts"


def run_productivity_analysis():
    """Analyzes tasks using Pandas and generates 3 visual charts."""
    if not os.path.exists(FILE_NAME):
        print("[Error] tasks.csv not found. Add some tasks first.")
        return

    try:
        df = pd.read_csv(FILE_NAME)
    except Exception as e:
        print(f"[Error] Failed to load data into Pandas: {e}")
        return

    if df.empty:
        print("[Info] No task records available for analysis.")
        return

    df["Hours_Spent"] = pd.to_numeric(df["Hours_Spent"], errors="coerce").fillna(0.0)

    total_tasks = len(df)
    completed_tasks = len(df[df["Status"] == "Completed"])
    in_progress_tasks = len(df[df["Status"] == "In Progress"])
    pending_tasks = len(df[df["Status"] == "Pending"])
    completion_rate = (completed_tasks / total_tasks) * 100
    total_hours = df["Hours_Spent"].sum()

    print("\n" + "=" * 55)
    print("           PRODUCTIVITY SUMMARY REPORT")
    print("=" * 55)
    print(f"Total Tasks Tracked      : {total_tasks}")
    print(f"Completed Tasks          : {completed_tasks}")
    print(f"In Progress Tasks        : {in_progress_tasks}")
    print(f"Pending Tasks            : {pending_tasks}")
    print(f"Overall Completion Rate  : {completion_rate:.2f}%")
    print(f"Total Productive Hours   : {total_hours:.2f} hrs")
    print("-" * 55)

    print("\nCategory-Wise Breakdown (Tasks & Hours):")
    cat_summary = df.groupby("Category").agg(
        Total_Tasks=("Task_ID", "count"),
        Total_Hours=("Hours_Spent", "sum")
    )
    print(cat_summary.to_string())
    print("=" * 55)

    # Generate and save charts
    os.makedirs(CHARTS_DIR, exist_ok=True)
    generate_charts(df)


def generate_charts(df):
    """Creates and saves 3 labelled PNG charts inside the charts/ folder."""
    try:
        # Chart 1: Task Status Distribution (Pie Chart)
        status_counts = df["Status"].value_counts()
        plt.figure(figsize=(6, 6))
        plt.pie(
            status_counts,
            labels=status_counts.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=["#4CAF50", "#FFC107", "#F44336"]
        )
        plt.title("Task Completion Status Distribution")
        plt.tight_layout()
        chart1_path = os.path.join(CHARTS_DIR, "1_status_distribution.png")
        plt.savefig(chart1_path)
        plt.close()

        # Chart 2: Hours Spent by Category (Bar Chart)
        cat_hours = df.groupby("Category")["Hours_Spent"].sum().sort_values(ascending=False)
        plt.figure(figsize=(8, 5))
        bars = plt.bar(cat_hours.index, cat_hours.values, color="#2196F3")
        plt.title("Total Hours Spent by Task Category")
        plt.xlabel("Category")
        plt.ylabel("Hours Spent")
        plt.grid(axis="y", linestyle="--", alpha=0.6)
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.1, f"{yval:.1f}h", ha="center", va="bottom")
        plt.tight_layout()
        chart2_path = os.path.join(CHARTS_DIR, "2_hours_by_category.png")
        plt.savefig(chart2_path)
        plt.close()

        # Chart 3: Tasks by Priority Level (Bar Chart)
        priority_order = ["High", "Medium", "Low"]
        priority_counts = df["Priority"].value_counts().reindex(priority_order, fill_value=0)
        plt.figure(figsize=(7, 5))
        plt.bar(priority_counts.index, priority_counts.values, color=["#E53935", "#FB8C00", "#43A047"])
        plt.title("Task Workload by Priority Level")
        plt.xlabel("Priority Level")
        plt.ylabel("Number of Tasks")
        plt.yticks(range(0, int(priority_counts.max()) + 2))
        plt.grid(axis="y", linestyle="--", alpha=0.6)
        plt.tight_layout()
        chart3_path = os.path.join(CHARTS_DIR, "3_tasks_by_priority.png")
        plt.savefig(chart3_path)
        plt.close()

        print(f"\n[Success] 3 charts generated and saved inside '{CHARTS_DIR}/':")
        print(f"  1. {chart1_path}")
        print(f"  2. {chart2_path}")
        print(f"  3. {chart3_path}")

    except Exception as e:
        print(f"[Error] Could not generate charts: {e}")