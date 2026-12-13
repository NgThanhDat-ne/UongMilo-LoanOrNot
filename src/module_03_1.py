import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import module_02_1 as m2_1
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import GridSearchCV

CATEGORICAL_COLS = ['State', 'BankState', 'IndustrySector',
                    'NewExist', 'UrbanRural', 'RevLineCr',
                    'LowDoc', 'IsFranchise', 'ApprovalMonth']

def sets_barchart(train_df, gap_df, test_df) -> None:
    split_counts = pd.Series({
    'Train': len(train_df),
    'Gap': len(gap_df),
    'Test': len(test_df)
})

    split_ratios = split_counts / split_counts.sum() * 100

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        split_counts.index,
        split_counts.values,
        color=['#3498DB', '#95A5A6', '#E67E22'],
        width=0.6
    )

    labels = [
        f'{count:,}\n({ratio:.2f}%)'
        for count, ratio in zip(split_counts, split_ratios)
    ]

    ax.bar_label(bars, labels=labels, padding=5)

    ax.set_title('Temporal Split Distribution')
    ax.set_xlabel('Dataset')
    ax.set_ylabel('Number of Loans')

    ax.set_ylim(0, split_counts.max() * 1.2)
    ax.ticklabel_format(style='plain', axis='y')
    ax.grid(axis='y', linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_xticks(
        range(3),
        ['Train\n(1987–2005)', 'Gap\n(2006–2008)', 'Test\n(2009–2010)']
    )

    plt.tight_layout()
    plt.show()

def derive_features(X):
    df = X.copy()

    df['IndustrySector'] = (
        df['NAICS']
        .astype('string')
        .str[:2]
        .map(m2_1.naics_mapping)
        .fillna('Unknown')
    )

    df['GuaranteeRatio'] = (
        df['SBA_Appv'] / df['GrAppv']
    ).where(df['GrAppv'] > 0)

    franchise = pd.to_numeric(
        df['FranchiseCode'],
        errors='coerce'
    )

    df['IsFranchise'] = 'Unknown'
    df.loc[franchise.isin([0, 1]), 'IsFranchise'] = 'No'
    df.loc[franchise > 1, 'IsFranchise'] = 'Yes'

    df['ApprovalYear'] = df['ApprovalDate'].dt.year
    df['ApprovalMonth'] = df['ApprovalDate'].dt.month

    df[CATEGORICAL_COLS] = (
        df[CATEGORICAL_COLS]
        .astype('string')
        .fillna('Unknown')
    )

    return df

def rmse(y_true, y_pred):
    return np.sqrt(mean_squared_error(y_true, y_pred))

def train_target_dist(y_train):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Target composition
    counts = pd.Series({
        'Zero': (y_train == 0).sum(),
        'Positive': (y_train > 0).sum()
    })

    ratios = counts / len(y_train) * 100

    bars = axes[0].bar(
        counts.index,
        counts.values,
        color=['#95A5A6', '#E67E22']
    )

    axes[0].bar_label(
        bars,
        labels=[f'{n:,}\n({r:.2f}%)'
                for n, r in zip(counts, ratios)],
        padding=5
    )

    axes[0].set_title('Training Target Composition')
    axes[0].set_xlabel('Target Group')
    axes[0].set_ylabel('Number of Loans')
    axes[0].set_ylim(0, counts.max() * 1.2)

    # Positive target distribution
    positive_targets = y_train[y_train > 0]

    bins = np.geomspace(
        positive_targets.min(),
        positive_targets.max(),
        40
    )

    axes[1].hist(
        positive_targets,
        bins=bins,
        color='#3498DB',
        edgecolor='white'
    )

    axes[1].set_xscale('log')
    axes[1].set_title('Positive Target Distribution')
    axes[1].set_xlabel('Gross Charge-Off Amount (USD, log scale)')
    axes[1].set_ylabel('Number of Loans')

    plt.tight_layout()
    plt.show()


def tune_model(pipeline, param_grid, X, y, cv):
    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        cv=cv,
        scoring='neg_root_mean_squared_error',
        refit=False,
        n_jobs=1,
        verbose=2,
        error_score='raise'
    )

    search.fit(X, y)

    return search


def get_best_fold_rmse(search, n_folds):
    return [
        -search.cv_results_[f'split{i}_test_score'][
            search.best_index_
        ]
        for i in range(n_folds)
    ]

def subgroup_rmse(df, column):
    return df.groupby(column, observed=True, dropna=False).agg(
        LoanCount=('Actual', 'size'),
        PositiveCount=('Actual', lambda x: (x > 0).sum()),
        BaselineRMSE=('Baseline_SE', lambda x: np.sqrt(x.mean())),
        RidgeRMSE=('Ridge_SE', lambda x: np.sqrt(x.mean())),
        HGBRMSE=('HGB_SE', lambda x: np.sqrt(x.mean()))
    ).sort_values('HGBRMSE', ascending=False)

def performance_gbarchart(final_results):
    ax = final_results[['Mean RMSE', 'Test RMSE']].rename(
    columns={'Mean RMSE': 'Mean Validation RMSE'}
    ).plot(
        kind='bar',
        figsize=(9, 5),
        color=['#3498DB', '#E67E22'],
        rot=0
    )

    for container in ax.containers:
        ax.bar_label(container, fmt='%.0f', padding=3)

    ax.set_title('Overall Model Performance Comparison')
    ax.set_xlabel('Model')
    ax.set_ylabel('RMSE (USD)')
    ax.set_ylim(0, final_results['Test RMSE'].max() * 1.2)
    ax.legend()

    plt.tight_layout()
    plt.show()

def plot_subgroup_rmse(df, title, top_n=None, min_loans=100):
    plot_df = df.loc[df['LoanCount'] >= min_loans].copy()

    if top_n is not None:
        top_groups = (
            plot_df.nlargest(top_n, 'HGBRMSE').index
            .union(plot_df.nlargest(top_n, 'RidgeRMSE').index)
        )
        plot_df = plot_df.loc[top_groups]

    plot_df = plot_df.sort_values('HGBRMSE')

    ax = plot_df[['BaselineRMSE', 'RidgeRMSE', 'HGBRMSE']].rename(
        columns={
            'BaselineRMSE': 'DummyRegressor',
            'RidgeRMSE': 'Ridge',
            'HGBRMSE': 'Histogram Gradient Boosting'
        }
    ).plot(
        kind='barh',
        figsize=(10, max(4, len(plot_df) * 0.65)),
        color=['#95A5A6', '#3498DB', '#E67E22']
    )

    ax.set_title(title)
    ax.set_xlabel('RMSE (USD)')
    ax.set_ylabel('Loan Group')
    ax.legend()

    plt.tight_layout()
    plt.show()


def feature_hbar(importance_df):
    importance_plot = importance_df.sort_values()

    ax = importance_plot.plot(
        kind='barh',
        figsize=(10, 6),
        color=['#3498DB', '#E67E22']
    )

    ax.axvline(0, color='black', linewidth=0.8)
    ax.set_title('Permutation Feature Importance by HGB')
    ax.set_xlabel('Mean Increase in RMSE (USD)')
    ax.set_ylabel('Feature')
    ax.legend()
    ax.grid(axis='x', linestyle='--', alpha=0.3)

    plt.tight_layout()
    plt.show()