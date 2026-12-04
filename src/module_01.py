from IPython.display import display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.axes import Axes
from matplotlib.collections import PolyCollection
from matplotlib.ticker import MaxNLocator, StrMethodFormatter

def statistics_numeric(eda: pd.DataFrame, numeric_cols: list) -> None:
    numeric = eda[numeric_cols]
    summary = numeric.describe().T
    summary["Zero values"] = (numeric == 0).sum()
    summary["Negative values"] = (numeric < 0).sum()
    summary = summary.round(2)


    q1 = numeric.quantile(0.25)
    q3 = numeric.quantile(0.75)
    iqr = q3 - q1
    outliers = (numeric < q1 - 1.5 * iqr) | (numeric > q3 + 1.5 * iqr)
    z_scores = (numeric - numeric.mean()) / numeric.std().replace(0, np.nan)

    outlier_counts = pd.DataFrame({
        "IQR outliers": outliers.sum(),
        "Z-score above 3": (z_scores.abs() > 3).sum()
    })

    result = pd.concat([summary, outlier_counts], axis=1, sort=False)
    display(result.style.format(
        lambda x: f"{x:,.2f}".rstrip("0").rstrip("."),
        na_rep="—",
    ))

def term_distribution(eda: pd.DataFrame) -> None:
    term = eda["Term"].dropna()
    term_bins = np.arange(0, term.max() + 12, 12)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(term, bins=term_bins, color="steelblue", edgecolor="white")
    ax.set(title="Term - full distribution (12-month bins)",
        xlabel="Loan term (months)", ylabel="Number of loans")
    ax.set_xlim(0, term_bins[-1])
    ax.set_xticks(np.arange(0, term_bins[-1] + 1, 60))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    plt.tight_layout()
    plt.show()

def noEmp_distribution(eda: pd.DataFrame) -> None:
    noemp = eda["NoEmp"].dropna()
    noemp_main = noemp[noemp <= 50]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(noemp_main, bins=np.arange(-0.5, 51.5, 1), color="steelblue", edgecolor="white")
    axes[0].set(title="NoEmp - 0 to 50 employees (1-employee bins)",
                xlabel="Number of employees", ylabel="Number of loans", xlim=(-0.5, 50.5))
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(noemp), bins=np.linspace(0, np.log1p(noemp.max()), 50),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 1, 5, 10, 50, 100, 1000, 9999]),
                    ["0", "1", "5", "10", "50", "100", "1,000", "9,999"])
    axes[1].set_yscale("log")
    axes[1].set(title="NoEmp - full range, including zero",
                xlabel="Employees (log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def createJob_distribution(eda: pd.DataFrame) -> None:
    createjob = eda["CreateJob"].dropna()
    createjob_main = createjob[createjob <= 30]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(createjob_main, bins=np.arange(-0.5, 31.5, 1), color="steelblue", edgecolor="white")
    axes[0].set(title="CreateJob - 0 to 30 jobs (1-job bins)",
                xlabel="Number of jobs created", ylabel="Number of loans", xlim=(-0.5, 30.5))
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(createjob), bins=np.linspace(0, np.log1p(createjob.max()), 50),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 1, 5, 10, 30, 100, 1000, 8800]),
                    ["0", "1", "5", "10", "30", "100", "1,000", "8,800"])
    axes[1].set_yscale("log")
    axes[1].set(title="CreateJob - full range, including zero",
                xlabel="Jobs created (log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def retainedJob_distribution(eda: pd.DataFrame) -> None:
    retainedjob = eda["RetainedJob"].dropna()
    retainedjob_main = retainedjob[retainedjob <= 60]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(retainedjob_main, bins=np.arange(-0.5, 61.5, 1), color="steelblue", edgecolor="white")
    axes[0].set(title="RetainedJob - 0 to 60 jobs (1-job bins)",
                xlabel="Number of jobs retained", ylabel="Number of loans", xlim=(-0.5, 60.5))
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(retainedjob), bins=np.linspace(0, np.log1p(retainedjob.max()), 50),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 1, 5, 10, 60, 100, 1000, 9500]),
                    ["0", "1", "5", "10", "60", "100", "1,000", "9,500"])
    axes[1].set_yscale("log")
    axes[1].set(title="RetainedJob - full range, including zero",
                xlabel="Jobs retained (log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def disbursementGross_distribution(eda: pd.DataFrame) -> None:
    disbursement = eda["DisbursementGross"].dropna()
    disbursement_main = disbursement[disbursement <= 1_500_000]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(disbursement_main, bins=np.arange(0, 1_500_001, 25_000),
                color="steelblue", edgecolor="white")
    axes[0].set(title="DisbursementGross - up to USD 1.5 million (25,000 USD bins)",
                xlabel="Amount disbursed (USD)", ylabel="Number of loans", xlim=(0, 1_500_000))
    axes[0].set_xticks([0, 300_000, 600_000, 900_000, 1_200_000, 1_500_000])
    axes[0].xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    axes[0].tick_params(axis="x", labelrotation=30)
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(disbursement), bins=np.linspace(0, np.log1p(disbursement.max()), 60),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 100, 1000, 10_000, 100_000, 1_000_000, 10_000_000]),
                    ["$0", "$100", "$1k", "$10k", "$100k", "$1m", "$10m"])
    axes[1].set_yscale("log")
    axes[1].set(title="DisbursementGross - full range, including zero",
                xlabel="Amount disbursed (USD, log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def balanceGross_distribution(eda: pd.DataFrame) -> None:
    balance = eda["BalanceGross"].dropna()
    balance_positive = balance[balance > 0]
    balance_zero_count = balance.eq(0).sum()
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].bar(["Zero balance", "Positive balance"], [balance_zero_count, len(balance_positive)],
                color=["steelblue", "darkorange"])
    axes[0].set_yscale("log")
    axes[0].set_ylim(1, len(balance) * 5)
    axes[0].set(title="BalanceGross - zero versus positive balances",
                ylabel="Number of loans (log scale)")
    axes[0].text(0, balance_zero_count * 1.15,
                f"{balance_zero_count:,} ({balance_zero_count/len(balance):.4%})", ha="center")
    axes[0].text(1, len(balance_positive) * 1.15,
                f"{len(balance_positive):,} ({len(balance_positive)/len(balance):.4%})", ha="center")
    axes[1].hist(balance_positive, bins=np.arange(0, balance_positive.max() + 100_000, 100_000),
                color="darkorange", edgecolor="white")
    axes[1].set(title=f"BalanceGross - all {len(balance_positive):,} positive balances ($100,000 bins)",
                xlabel="Outstanding balance (USD)", ylabel="Number of loans", xlim=(0, 1_000_000))
    axes[1].xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    axes[1].tick_params(axis="x", labelrotation=30)
    axes[1].yaxis.set_major_locator(MaxNLocator(integer=True))
    plt.tight_layout()
    plt.show()


def chgOffPrinGr_distribution(eda: pd.DataFrame) -> None:
    chargeoff = eda["ChgOffPrinGr"].dropna()
    chargeoff_positive = chargeoff[chargeoff > 0]
    chargeoff_zero_count = chargeoff.eq(0).sum()
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].bar(["Zero amount", "Positive amount"], [chargeoff_zero_count, len(chargeoff_positive)],
                color=["steelblue", "darkorange"])
    axes[0].set_ylim(0, len(chargeoff) * 1.05)
    axes[0].set(title="ChgOffPrinGr - zero versus positive amounts", ylabel="Number of loans")
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[0].text(0, chargeoff_zero_count + len(chargeoff) * 0.02,
                f"{chargeoff_zero_count:,} ({chargeoff_zero_count/len(chargeoff):.2%})", ha="center")
    axes[0].text(1, len(chargeoff_positive) + len(chargeoff) * 0.02,
                f"{len(chargeoff_positive):,} ({len(chargeoff_positive)/len(chargeoff):.2%})", ha="center")
    axes[1].hist(chargeoff_positive,
                bins=np.geomspace(chargeoff_positive.min(), chargeoff_positive.max(), 50),
                color="darkorange", edgecolor="white")
    axes[1].set_xscale("log")
    axes[1].set_yscale("log")
    axes[1].set_xticks([1, 100, 1000, 10_000, 100_000, 1_000_000],
                    ["$1", "$100", "$1k", "$10k", "$100k", "$1m"])
    axes[1].set(title="ChgOffPrinGr - all positive amounts (log-spaced bins)",
                xlabel="Charged-off principal (USD, log scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def grAppv_distribution(eda: pd.DataFrame) -> None:
    grappv = eda["GrAppv"].dropna()
    grappv_main = grappv[grappv <= 1_500_000]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(grappv_main, bins=np.arange(0, 1_500_001, 25_000), color="steelblue", edgecolor="white")
    axes[0].set(title="GrAppv - up to USD 1.5 million (25,000 USD bins)",
                xlabel="Bank-approved amount (USD)", ylabel="Number of loans", xlim=(0, 1_500_000))
    axes[0].set_xticks([0, 300_000, 600_000, 900_000, 1_200_000, 1_500_000])
    axes[0].xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    axes[0].tick_params(axis="x", labelrotation=30)
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(grappv), bins=np.linspace(0, np.log1p(grappv.max()), 60),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 100, 1000, 10_000, 100_000, 1_000_000, 5_000_000]),
                    ["$0", "$100", "$1k", "$10k", "$100k", "$1m", "$5m"])
    axes[1].set_yscale("log")
    axes[1].set(title="GrAppv - full range",
                xlabel="Bank-approved amount (USD, log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def SBA_Appv_distribution(eda: pd.DataFrame) -> None:
    sbaappv = eda["SBA_Appv"].dropna()
    sbaappv_main = sbaappv[sbaappv <= 1_000_000]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4))
    axes[0].hist(sbaappv_main, bins=np.arange(0, 1_000_001, 25_000), color="steelblue", edgecolor="white")
    axes[0].set(title="SBA_Appv - up to USD 1 million (25,000 USD bins)",
                xlabel="SBA-guaranteed amount (USD)", ylabel="Number of loans", xlim=(0, 1_000_000))
    axes[0].set_xticks([0, 200_000, 400_000, 600_000, 800_000, 1_000_000])
    axes[0].xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    axes[0].tick_params(axis="x", labelrotation=30)
    axes[0].yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    axes[1].hist(np.log1p(sbaappv), bins=np.linspace(0, np.log1p(sbaappv.max()), 60),
                color="steelblue", edgecolor="white")
    axes[1].set_xticks(np.log1p([0, 100, 1000, 10_000, 100_000, 1_000_000, 5_000_000]),
                    ["$0", "$100", "$1k", "$10k", "$100k", "$1m", "$5m"])
    axes[1].set_yscale("log")
    axes[1].set(title="SBA_Appv - full range",
                xlabel="SBA-guaranteed amount (USD, log1p scale)", ylabel="Number of loans (log scale)")
    plt.tight_layout()
    plt.show()

def statistics_categorical(eda: pd.DataFrame, categorical_col: str) -> None:
    counts = eda[categorical_col].value_counts()
    print("Column:", categorical_col)
    print("The number of different values:", eda[categorical_col].nunique())
    if counts.iloc[0] == counts.iloc[-1]:
        print("All values are the same frequency:", counts.iloc[0])
    else:
        max_count = counts.max()
        if counts[counts == max_count].shape[0] > 1:
            print("The most frequent values are:")
            for value in counts[counts == max_count].index:
                print(f"  {value}: {max_count}")
        else:
            print("The most frequent value is", counts.index[0], "with count:", counts.iloc[0])
            print("The second most frequent value is", counts.index[1], "with count:", counts.iloc[1])


def show_some_cleaned(eda: pd.DataFrame, col: str, cleaned: pd.Series) -> None:
    name_pairs = (
        pd.DataFrame({"Raw": eda[col], "Cleaned": cleaned})
        .groupby(["Cleaned", "Raw"], sort=False)
        .size()
        .reset_index(name="Loan_count")
    )

    name_pairs["Raw_variants"] = (
        name_pairs.groupby("Cleaned")["Raw"].transform("size")
    )

    merged_names = (
        name_pairs.loc[name_pairs["Raw_variants"] > 1]
        .sort_values(
            ["Raw_variants", "Cleaned", "Loan_count"],
            ascending=[False, True, False],
        )
    )

    display(merged_names.head(10).assign(
        Raw=lambda df: df["Raw"].map(repr)
    ))
def independent_missing(eda: pd.DataFrame, cols: list) -> pd.DataFrame:
    numeric = eda[cols]
    num_zero = (numeric == 0).sum()
    num_nan = (numeric.isna()).sum()
    stat_df = pd.concat({'Number of NaN': num_nan, 'Number of Zero': num_zero}, axis=1)
    stat_df = stat_df.set_index(pd.Series(cols))
    return stat_df

def heatmap_relationship(eda: pd.DataFrame, cols: list) -> None:
    pearson = eda[cols].corr(method="pearson")
    spearman = eda[cols].corr(method="spearman")

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    for ax, matrix, title in zip(axes, [pearson, spearman], ["Pearson", "Spearman"]):
        sns.heatmap(matrix, ax=ax, cmap="vlag", center=0, vmin=-1, vmax=1, square=True)
        ax.set_title(title)
    plt.tight_layout()
    plt.show()

def numerical_by_business(eda:pd.DataFrame, cols: list) -> None:
    grouped = eda.groupby(cols, dropna=False)
    result = pd.DataFrame({
        "Number of loans": grouped.size(),
        "Median approved amount": grouped["GrAppv"].median(),
        "Median term (months)": grouped["Term"].median(),
        "Median employee count": grouped["NoEmp"].median()
    })
    display(result.round(2))