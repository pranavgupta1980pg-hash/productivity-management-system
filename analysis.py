"""
analysis.py
Creates a productivity report with Pandas and saves charts with Matplotlib.
"""

import os

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # save charts as images without opening a window
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHARTS_DIR = os.path.join(BASE_DIR, "charts")

STATUS_COLORS = {
    "Completed": "#4CAF50",
    "Pending": "#F44336",
    "In Progress": "#FF9800",
}

PRIORITY_COLORS = ["#E53935", "#FB8C00", "#43A047"]  # High, Medium, Low


def build_dataframe(tasks):
    """Convert the list of task dictionaries into a Pandas DataFrame."""
    df = pd.DataFrame(tasks, columns=[
        "task_id",
        "name",
        "description",
        "category",
        "priority",
        "due_date",
        "status",
        "completed_on",
    ])
    df["due_date"] = pd.to_datetime(df["due_date"], errors="coerce")
    df["completed_on"] = pd.to_datetime(df["completed_on"], errors="coerce")
    return df


def productivity_report(tasks):
    """Print a summary report of all tasks."""
    if len(tasks) == 0:
        print("\nNo tasks found. Add some tasks first.")
        return

    df = build_dataframe(tasks)

    total = len(df)
    completed = int((df["status"] == "Completed").sum())
    pending = int((df["status"] == "Pending").sum())
    in_progress = int((df["status"] == "In Progress").sum())
    completion_rate = (completed / total) * 100

    print("\n========= PRODUCTIVITY REPORT =========")
    print("Total Tasks       : " + str(total))
    print("Completed Tasks   : " + str(completed))
    print("Pending Tasks     : " + str(pending))
    print("In Progress       : " + str(in_progress))
    print("Completion Rate   : " + f"{completion_rate:.1f}%")

    print("\nCategory-wise Tasks:")
    category_counts = df["category"].value_counts()
    for category, count in category_counts.items():
        print("  " + f"{category:<12}" + ": " + str(count))

    print("\nPriority-wise Tasks:")
    priority_counts = (
        df["priority"]
        .value_counts()
        .reindex(["High", "Medium", "Low"])
        .fillna(0)
        .astype(int)
    )
    for priority, count in priority_counts.items():
        print("  " + f"{priority:<12}" + ": " + str(count))

    # Extra insight: pending tasks whose due date has passed
    today = pd.Timestamp.today().normalize()
    overdue = df[(df["status"] != "Completed") & (df["due_date"] < today)]

    print("\nOverdue Tasks     : " + str(len(overdue)))
    if len(overdue) > 0:
        print("Overdue task names:")
        for name in overdue["name"].tolist():
            print("  - " + name)

    print("\nInsights:")
    if category_counts.empty:
        print("  - No category data available.")
    else:
        print("  - Most tasks are in the '" + str(category_counts.idxmax()) + "' category.")

    high_pending = df[(df["priority"] == "High") & (df["status"] != "Completed")]
    print("  - High priority tasks not completed: " + str(len(high_pending)))

    if completion_rate >= 75:
        print("  - Good progress! Most tasks are completed.")
    elif completion_rate >= 40:
        print("  - Average progress. Try to finish pending tasks.")
    else:
        print("  - Low completion rate. Focus on high priority tasks first.")

    print("=======================================")


def save_status_pie(df):
    """Pie chart: completed vs pending vs in-progress tasks."""
    counts = (
        df["status"]
        .value_counts()
        .reindex(["Completed", "Pending", "In Progress"])
        .fillna(0)
    )
    counts = counts[counts > 0]
    if counts.empty:
        return None

    fig, ax = plt.subplots(figsize=(6, 5))
    ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=[STATUS_COLORS[label] for label in counts.index],
        wedgeprops={"edgecolor": "white"},
    )
    ax.set_title("Completed vs Pending Tasks")
    ax.axis("equal")
    ax.legend(counts.index, loc="upper right")

    path = os.path.join(CHARTS_DIR, "status_pie.png")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return path


def save_bar_chart(series, title, xlabel, ylabel, filename, colors):
    """Helper function to draw and save a labelled bar chart."""
    if series.empty:
        return None

    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(series.index, series.values, color=colors)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            str(int(height)),
            ha="center",
            va="bottom",
        )

    path = os.path.join(CHARTS_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return path


def save_completion_trend(df):
    """Line chart: cumulative completed tasks over time."""
    done = df[df["status"] == "Completed"].dropna(subset=["completed_on"]).copy()
    if done.empty:
        return None

    done["day"] = done["completed_on"].dt.date
    daily = done.groupby("day").size().sort_index().cumsum()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(daily.index, daily.values, marker="o", color="#1E88E5", linewidth=2)
    ax.set_title("Task Completion Over Time")
    ax.set_xlabel("Completion Date")
    ax.set_ylabel("Cumulative Completed Tasks")
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.autofmt_xdate()

    path = os.path.join(CHARTS_DIR, "completion_trend.png")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return path


def generate_charts(tasks):
    """Create all four charts and save them in the charts folder."""
    if len(tasks) == 0:
        print("\nNo tasks found. Add some tasks before generating charts.")
        return

    os.makedirs(CHARTS_DIR, exist_ok=True)
    df = build_dataframe(tasks)

    category_counts = df["category"].value_counts()
    category_colors = ["#42A5F5", "#66BB6A", "#AB47BC", "#FFA726", "#8D6E63"]

    priority_counts = (
        df["priority"]
        .value_counts()
        .reindex(["High", "Medium", "Low"])
        .fillna(0)
        .astype(int)
    )

    saved = []

    try:
        pie_path = save_status_pie(df)
        if pie_path:
            saved.append(pie_path)

        category_path = save_bar_chart(
            category_counts,
            "Tasks in Each Category",
            "Category",
            "Number of Tasks",
            "category_bar.png",
            category_colors[:len(category_counts)],
        )
        if category_path:
            saved.append(category_path)

        priority_path = save_bar_chart(
            priority_counts,
            "High, Medium and Low Priority Tasks",
            "Priority",
            "Number of Tasks",
            "priority_bar.png",
            PRIORITY_COLORS,
        )
        if priority_path:
            saved.append(priority_path)

        trend_path = save_completion_trend(df)
        if trend_path:
            saved.append(trend_path)

    except OSError as error:
        print("\nError: could not save the chart images (" + str(error) + ").")
        return

    if len(saved) == 0:
        print("\nNot enough data to generate charts.")
        return

    print("\nCharts generated successfully:")
    for path in saved:
        print("  - " + os.path.relpath(path, BASE_DIR))
    print("Open the charts folder to view the PNG images.")
