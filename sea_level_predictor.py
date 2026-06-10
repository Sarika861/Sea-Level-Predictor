import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():

    # Load data
    df = pd.read_csv("epa-sea-level.csv")

    # =========================
    # FIX: Convert date to year
    # =========================
    df["Year"] = pd.to_datetime(df["Year"]).dt.year

    # Ensure numeric sea level
    df["CSIRO Adjusted Sea Level"] = pd.to_numeric(
        df["CSIRO Adjusted Sea Level"],
        errors="coerce"
    )

    # Drop NaN only where needed
    df = df.dropna(subset=["Year", "CSIRO Adjusted Sea Level"])

    # Convert safely
    df["Year"] = df["Year"].astype(int)

    years = df["Year"].values
    levels = df["CSIRO Adjusted Sea Level"].values

    # =========================
    # PLOT
    # =========================
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(years, levels, alpha=0.7)

    # =========================
    # LINE 1 (ALL DATA)
    # =========================
    res = linregress(years, levels)

    years_all = np.arange(years.min(), 2051)

    ax.plot(
        years_all,
        res.intercept + res.slope * years_all,
        "r",
        label="All Data Trend"
    )

    # =========================
    # LINE 2 (2000+)
    # =========================
    df_2000 = df[df["Year"] >= 2000]

    res_2000 = linregress(
        df_2000["Year"].values,
        df_2000["CSIRO Adjusted Sea Level"].values
    )

    years_2000 = np.arange(2000, 2051)

    ax.plot(
        years_2000,
        res_2000.intercept + res_2000.slope * years_2000,
        "g",
        label="2000 Trend"
    )

    # Labels
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    ax.legend()

    fig.savefig("sea_level_plot.png")

    return ax