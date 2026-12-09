# Matplotlib charts

import matplotlib.pyplot as plt

import pandas as pd

from analysis.statistics import calculate_statistics, validated_grades


def make_average_chart(data: pd.DataFrame):
    #avg grade for each school period
    results = calculate_statistics(data)
    averages = [results[f"average_{period}"] for period in ("g1", "g2", "g3")]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(["G1", "G2", "G3"], averages, color="#3274a1")
    ax.set(ylim=(0, 20), ylabel="Average grade (out of 20)", title="Average grade by period")

    
    fig.tight_layout()
    
    return fig





def make_distribution_chart(data: pd.DataFrame):
    # Show num of student in each range of final grades
    final_grades = validated_grades(data)["G3"]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(final_grades, bins=range(22), color="#3274a1", edgecolor="white")
    ax.axvline(10, color="#cf5c36", linestyle="--", label="Passing starts at 10")
    ax.set(xlim=(0, 21), xlabel="Final grade (G3)", ylabel="Number of students",
           title="Final grade distribution")
    ax.set_xticks([0, 5, 10, 15, 20])
    
    ax.legend()
    fig.tight_layout()

    return fig




def make_comparison_chart(summary: pd.DataFrame, metric: str):
    # Show result chrt for each compare group

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(summary["Group"].astype(str), summary[metric], color="#3274a1")
    ax.set(ylabel="Percent" if metric == "Pass rate" else "Grade out of 20", title=f"{metric} by group")
    ax.set_ylim(0, 100 if metric == "Pass rate" else 20)

    ax.tick_params(axis="x", labelrotation=20)

    
    fig.tight_layout()
    
    return fig

