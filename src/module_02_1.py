import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
naics_mapping = {
    "11": "Agriculture, Forestry, Fishing and Hunting",
    "21": "Mining, Quarrying, and Oil and Gas Extraction",
    "22": "Utilities",
    "23": "Construction",
    "31": "Manufacturing",
    "32": "Manufacturing",
    "33": "Manufacturing",
    "42": "Wholesale Trade",
    "44": "Retail Trade",
    "45": "Retail Trade",
    "48": "Transportation and Warehousing",
    "49": "Transportation and Warehousing",
    "51": "Information",
    "52": "Finance and Insurance",
    "53": "Real Estate and Rental and Leasing",
    "54": "Professional, Scientific, and Technical Services",
    "55": "Management of Companies and Enterprises",
    "56": "Administrative and Support and Waste Management and Remediation Services",
    "61": "Educational Services",
    "62": "Health Care and Social Assistance",
    "71": "Arts, Entertainment, and Recreation",
    "72": "Accommodation and Food Services",
    "81": "Other Services (except Public Administration)",
    "92": "Public Administration"
}

termgroup_bins = [0, 12, 60, 120, 240, np.inf]

termgroup_labels = [
    "Very short-term",
    "Short-term",
    "Medium-term",
    "Long-term",
    "Very long-term"
]

state_mapping_sta = {
    "Alabama": "AL",
    "Alaska": "AK",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "Florida": "FL",
    "Georgia": "GA",
    "Hawaii": "HI",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY",
    "District of Columbia": "DC"
}

def bootstrap_by_state(differences, loan_counts,
                       n_bootstrap=5000, seed=42):

    rng = np.random.default_rng(seed)

    differences = differences.to_numpy()
    loan_counts = loan_counts.to_numpy()

    n_states = len(differences)

    sampled_indices = rng.integers(
        0,
        n_states,
        size=(n_bootstrap, n_states)
    )

    sampled_differences = differences[sampled_indices]
    sampled_weights = loan_counts[sampled_indices]

    bootstrap_results = (
        (sampled_differences * sampled_weights).sum(axis=1)
        / sampled_weights.sum(axis=1)
    )

    return bootstrap_results

def bootstrap_histogram(bootstrap_results, ci_lower, ci_upper) -> None:
    plt.hist(bootstrap_results, bins=40, edgecolor="black")

    plt.axvline(
    ci_lower, color="red", linestyle="--",
    label=f"95% CI [{ci_lower:.2f}, {ci_upper:.2f}] pp"
    )

    plt.axvline(ci_upper, color="red", linestyle="--")

    plt.axvline(
    0, color="black", linestyle=":",
    label="No difference (0 pp)"
    )

    plt.xlabel("Adjusted Difference (pp)")
    plt.ylabel("Frequency")
    plt.title("Bootstrap Distribution of Adjusted Differences")
    plt.legend(loc="upper right")
    plt.tight_layout()
    plt.show()

def chargeoffrate_groupedbarchart(comparison_df) -> None:
    overall = comparison_df.loc["Overall"]

    plot_df = pd.DataFrame({
        "Rising": [
            overall["CrudeRate_Rising"],
            overall["StandardizedRate_Rising"]
        ],
        "Falling": [
            overall["CrudeRate_Falling"],
            overall["StandardizedRate_Falling"]
        ]
    }, index=["Crude", "Standardized"]) * 100

    ax = plot_df.plot.bar(
        figsize=(8, 5),
        rot=0,
        color=["#E69F00", "#0072B2"]
    )

    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f%%", padding=3)

    ax.set_ylabel("Charge-off Rate (%)")
    ax.set_title("Crude and Standardized Charge-off Rates")
    ax.set_ylim(0, plot_df.max().max() * 1.2)
    ax.legend(title="Unemployment Trend")

    plt.tight_layout()
    plt.show()

def adjusteddifference_hrztbarchart(comparison_df, overall) -> None:
    state_diff = (
    comparison_df.drop(index="Overall")["AdjustedDifference"]
    .sort_values()
    )

    colors = np.where(
        state_diff > 0, "#E69F00", "#0072B2"
    )

    fig, ax = plt.subplots(figsize=(9, 12))

    ax.barh(state_diff.index, state_diff, color=colors)

    ax.axvline(0, color="black", linestyle=":")

    ax.axvline(
        overall["AdjustedDifference"],
        color="red",
        linestyle="--",
        label=f"Overall: {overall['AdjustedDifference']:.2f} pp"
    )

    ax.set_xlabel("Adjusted Difference (pp): Rising − Falling")
    ax.set_ylabel("State")
    ax.set_title("Adjusted Charge-off Rate Differences by State")
    ax.legend()

    plt.tight_layout()
    plt.show()