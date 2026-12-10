# Final Project
    Course: CSC17104 - Programming for Data Science
    Group name: UongMilo

## Group Members

| Student ID | Full Name |
| --- | --- |
| 24127021 | Nguyễn Thành Đạt |
| 24127024 | Trần Huỳnh Mạnh Đạt |
| 24127095 | Vũ Duy Nhất |

## Question Ownership

| Question ID | Research Question | Owner | Type |
|---|---|---|---|
| Q1 | For loans disbursed in the same state, how does the charge-off rate differ between years of rising and falling unemployment after accounting for industry and loan term? | Vũ Duy Nhất | Non Machine Learning |
| Q2 | At the time an SBA loan is approved, how accurately can a portfolio risk analyst estimate the gross principal that will be charged off within 36 months, and for which types of loans are the estimates least accurate? | Vũ Duy Nhất | Machine Learning |
| Q3 | Among SBA loans approved in fiscal years 2001–2009, how does the franchise–independent charge-off rate gap differ between new and existing businesses, and how does it vary by approval period, approved amount and industry? | Nguyễn Thành Đạt | Non Machine Learning |
| Q4 | Among approved SBA loans, how accurately can profile fields assumed to be available before approval predict the gross approved amount band in later approval years (below USD 50,000, USD 50,000 to 150,000 inclusive, or above USD 150,000)? | Nguyễn Thành Đạt | Machine Learning |
| Q5 | Among loans approved in the same fiscal year and loan-size band, how does the SBA guarantee share differ between new and established businesses? | Trần Huỳnh Mạnh Đạt | Non Machine Learning |
| Q6 | Using information available at SBA loan approval, how accurately can a lending operations team predict the number of days until recorded disbursement for loans approved in later years, and which loan groups have the largest prediction errors? | Trần Huỳnh Mạnh Đạt | Machine Learning |

## Task Breakdown

| Task | Description | Assignee | Deliverable | Status |
| --- | --- | --- | --- | --- |
| Data collection | Collect the dataset and document its source. | Whole Team | Raw dataset and source documentation | Done |
| Data exploration | Explore data quality and prepare the dataset for analysis. | Duy Nhất | Exploration notebook and cleaned dataset | Vadlidating |
| Q1 analysis | Link loans to state unemployment data by disbursement year and compare charge-off rates between years of rising and falling unemployment within the same state, accounting for industry and loan term. | Duy Nhất | [`02_analysis_1.ipynb`](notebooks/02_analysis_1.ipynb) | To do |
| Q2 modeling | Estimate gross principal charged off within 36 months of approval using approval-time information, compare against a simple baseline with a time-based split and sufficient follow-up, and examine prediction errors by loan group. | Duy Nhất | [`03_ml_question_1.ipynb`](notebooks/03_ml_question_1.ipynb) | To do |
| Q3 analysis | Estimate franchise–independent charge-off rate gaps by business status, standardize rates to a common mix of approval periods, amount bands and industries, and report bootstrap intervals and sensitivity checks. | Thành Đạt | [`02_analysis_2.ipynb`](notebooks/02_analysis_2.ipynb) | Done |
| Q4 modeling | Classify the gross approved amount into three bands using seven profile fields assumed to be available before approval. Tune Random Forest and a decision tree on earlier years and compare them with a majority-class baseline on 2011–2014 approvals. | Thành Đạt | [`03_ml_question_2.ipynb`](notebooks/03_ml_question_2.ipynb) | Done |
| Q5 analysis | Compare the SBA guarantee share (`SBA_Appv / GrAppv`) between new and established businesses within the same approval fiscal year and loan-size band, reporting group sizes and differences. | Mạnh Đạt | [`02_analysis_3.ipynb`](notebooks/02_analysis_3.ipynb) | To do |
| Q6 modeling | Predict days from approval to recorded disbursement using approval-time information, compare against a simple baseline on later approval years, and examine prediction errors by loan group. | Mạnh Đạt | [`03_ml_question_3.ipynb`](notebooks/03_ml_question_3.ipynb) | To do |
| Documentation and review | Summarize findings and review project deliverables. | Whole team | Completed README and final notebooks | To do |

## Dataset Description

This project uses **National SBA**, a historical dataset of U.S. Small Business Administration (SBA) guaranteed loans. The SBA guarantees part of a loan to help small businesses obtain financing while reducing the lending bank's exposure to losses. Each row represents a loan, with information about the borrower, lender, business characteristics, loan terms, financing amounts, and repayment outcome.

The dataset accompanies Min Li, Amy Mickel, and Stanley Taylor's (2018) paper, [“Should This Loan be Approved or Denied?”: A Large Dataset with Class Assignment Guidelines](https://doi.org/10.1080/10691898.2018.1434342), published in *Journal of Statistics Education*, 26(1), 55–66. The paper uses historical loan outcomes to teach credit risk assessment: students estimate default probabilities, validate a classification model, and explain a lending recommendation.

### Dataset Overview

| Item | Description |
| --- | --- |
| Local file | [`data/raw/SBAnational.csv`](data/raw/SBAnational.csv) |
| Size | 899,164 records and 27 columns, verified from the local CSV |
| Observation | One SBA-guaranteed loan |
| Geographic scope | The 50 U.S. states and Washington, D.C., as described in the paper |
| Time coverage | The paper describes historical data from 1987–2014; the local `ApprovalFY` column also contains earlier years and the nonstandard value `1976A`, which require investigation during cleaning |
| Repayment field | `MIS_Status`: `P I F` means paid in full; `CHGOFF` means charged off/defaulted |
| Local repayment counts | 739,609 paid in full, 157,558 charged off, and 1,997 missing outcomes |
| Analytical scope | Study approved amounts, repayment outcomes, and disbursement timing |

The columns describe several aspects of each loan:

| Information Group | Example Variables |
| --- | --- |
| Borrower and lender | `Name`, `City`, `State`, `Zip`, `Bank`, `BankState` |
| Business characteristics | `NAICS` (industry), `NoEmp`, `NewExist`, `FranchiseCode`, `UrbanRural` |
| Employment impact | `CreateJob`, `RetainedJob` |
| Loan terms and programs | `ApprovalDate`, `ApprovalFY`, `Term` (months), `RevLineCr`, `LowDoc` |
| Financing amounts | `GrAppv` (bank-approved amount), `SBA_Appv` (SBA-guaranteed amount), `DisbursementGross` |
| Repayment and default | `MIS_Status`, `ChgOffDate`, `ChgOffPrinGr`, `BalanceGross` |

The records describe loans already granted. The project uses the full National SBA file. The paper also documents a separate 2,102-record **SBA Case** subset for California businesses in the real estate and rental and leasing sector.

Before modeling, the data require checks for missing values, inconsistent category codes, currency formatting, and date interpretation. Paid-in-full loans substantially outnumber defaults, so evaluation should account for class imbalance. Predictors must also be available at the intended decision time: default dates and charged-off amounts would reveal the outcome and cause target leakage. Historical coverage and selection of previously granted loans limit how broadly results can be generalized.

### Source and License

- **Original source:** U.S. Small Business Administration, distributed with the [Li, Mickel, and Taylor (2018) paper](https://doi.org/10.1080/10691898.2018.1434342).
- **Dataset distribution:** [Should This Loan be Approved or Denied? on Kaggle](https://www.kaggle.com/datasets/mirbektoktogaraev/should-this-loan-be-approved-or-denied), published by Mirbek Toktogaraev.
- **Dataset license:** The Kaggle distribution lists [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/). Reuse requires appropriate attribution, a license link, and an indication of changes; shared adaptations must follow the ShareAlike terms.
- **Paper license:** The accompanying article states CC BY 4.0, separately from the Kaggle dataset's listed license.

### Related Public Notebooks

The dataset's [public notebooks page](https://www.kaggle.com/datasets/mirbektoktogaraev/should-this-loan-be-approved-or-denied/code) lists about 40 notebooks. In November 2026 we searched the source code of the 35 notebooks that were publicly accessible for the columns and methods used by our questions. We scanned keywords and the related code sections; we did not read every notebook in full. The survey will be extended as the remaining questions are finalized.

For Q1 and Q2, we revisited that page on November 26, 2026. Kaggle's listing API returned 43 notebook entries for this dataset. We retrieved eight notebooks through the public notebook API, confirmed that each appeared in the dataset's listing, and inspected the source cells relevant to geography, economic conditions, prediction targets and validation. The comparisons below describe selected examples from this targeted review; they do not establish that no other public notebook addresses these questions.

**Relation to Q1.** [SBA Loan Approval Analysis](https://www.kaggle.com/code/kevinm6720/sba-loan-approval-analysis) calculates default percentages by state, plots loan outcomes by disbursement year, and compares default percentages using a `GreatRecession` flag constructed from disbursement year and loan term. [Small Businesses Loans Analysis](https://www.kaggle.com/code/yfwei36/small-businesses-loans-analysis) plots default rates separately by `State`, industry (`Econ_Sector`) and `ApprovalFY`, and compares loan terms by repayment outcome. These analyses provide references for geographic, industry and time comparisons. Neither notebook joins external state-year unemployment data or compares years of rising and falling unemployment within the same state while accounting for both industry and loan term. Q1 will make that comparison by linking unemployment changes to the loan's state and disbursement year. A national recession flag is not the same exposure as a change in a particular state's unemployment rate. The analysis will report associations rather than claim that unemployment changes cause charge-offs.

**Relation to Q2.** [Train Model: How Much to Approve?](https://www.kaggle.com/code/felixcor/train-model-how-much-to-approve) fits a `RandomForestRegressor` to predict `SBA_Appv` for Oklahoma loans, uses a random 80/20 train/test split, and reports MAE, MSE and R-squared. It offers an example of evaluating a monetary prediction, but its target is the SBA-guaranteed approval amount, not future charged-off principal. Its numeric-feature selection also retains `BalanceGross`, which Q2 must exclude from approval-time predictors. [Assess Creditworthiness & Loan Amount](https://www.kaggle.com/code/munawarabbasi/assess-creditworthiness-loan-amount) instead fits logistic regression to the binary repayment outcome `MIS_Status_PIF`, removes `ChgOffPrinGr` and `ChgOffDate` from its predictors, and uses a random 70/30 split. Despite its title, that model does not predict a dollar loss over a fixed horizon.

Q2 will predict gross principal charged off within 36 months of approval across the eligible loan population. `ChgOffDate` and `ChgOffPrinGr` will be used to construct the target, not as predictors; loans without a charge-off in that window need sufficient observed follow-up before being assigned zero loss. Evaluation will compare against a simple baseline on later approval years and report errors in dollars, including errors by loan group. None of the eight inspected notebooks was found to combine this target, 36-month follow-up, approval-time predictors and temporal evaluation. Any preprocessing or modeling approach reused from these notebooks will be cited where used.

**Relation to Q3.** In the group's review, about 20 notebooks used `FranchiseCode` and `NewExist`, commonly as classification inputs or for separate comparisons of default rates. Q3 estimates the franchise–independent charge-off rate gap separately for new and existing businesses. It compares those gaps using a common mix of approval periods, approved amount bands and industries, and reports bootstrap confidence intervals. [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model) · [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project)

**Relation to Q4.** The group's review of *Train Model: How Much to Approve?* found that it predicts the guaranteed amount (`SBA_Appv`) for Oklahoma loans using Random Forest regression and a random split. Q4 predicts three bands of the gross amount approved by the bank (`GrAppv`) for eligible National SBA loans and tests on later approval years. It excludes `SBA_Appv` from the predictors because the guarantee is tied to the approved amount. The dataset lacks field-level timestamps, so availability of the seven profile fields at application review is an assumption. [Train Model: How Much to Approve?](https://www.kaggle.com/code/felixcor/train-model-how-much-to-approve)

For Q5 and Q6, we inspected the relevant source cells of four public SBA notebooks on November 21, 2026, using Kaggle's public notebook API. This targeted review covers the examples below; it does not establish that no other notebook addresses these questions.

**Relation to Q5.** [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model) creates `Portion_SBA_Bank = SBA_Appv / GrAppv` as a feature for default classification. It also plots counts of new and existing businesses by approval fiscal year, but those counts do not compare guarantee shares. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) similarly constructs `ratio_sba_gr` from the two approved amounts for classifying `MIS_Status`. These examples provide references for defining the ratio. Q5 instead treats guarantee share as the quantity to compare between business types within the same fiscal year and loan-size band, with group sizes reported alongside the differences. This is a descriptive comparison; it does not establish that business age causes a difference in guarantees. Any reused preprocessing approach will be cited where used.

**Relation to Q6.** [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project) calculates `DaysToDisbursement` from `DisbursementDate - ApprovalDate`, converts it to days, and removes negative intervals. It uses this variable as an input to `MIS_Status` classification with a random train/test split. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) also creates this interval, named `disbursement_term`, as a classification feature; its preprocessing fills missing disbursement dates with approval dates. For Q6, that would create artificial zero-day target values, so we will assess missing and inconsistent dates separately. [Dataset Exploration](https://www.kaggle.com/code/islandemiaj/dataset-exploration) demonstrates an out-of-time holdout based on approval dates, but uses a different SBA dataset and a loan-status classification target. Q6 will instead predict the interval itself using only approval-time information, compare with a simple baseline on later approval years, and report errors in days across loan groups. These notebooks inform the preparation and evaluation plan; they do not provide results for Q6.

## Question List and Key Findings

| Question ID | Research Question | Key Findings | Supporting Evidence | Related Notebook |
| --- | --- | --- | --- | --- |
| Q1 | TBD | Pending analysis | TBD: figure, table, or metric | [Analysis](notebooks/02_analysis.ipynb) |
| Q2 | TBD | Pending analysis | TBD: figure, table, or metric | [Analysis](notebooks/02_analysis.ipynb) |
| Q3 | How did the franchise–independent charge-off rate gap differ between new and existing businesses for loans approved in FY 2001–2009? | The standardized franchise–independent gap was **+1.97 percentage points** for new businesses and **−6.74 points** for existing businesses. The gap was higher for new businesses in every approval period and amount band. The 95% interval for the difference between gaps was above zero in 7 of 15 reported industries. | The full sample included 490,279 loans. Across 66 strata with 351,634 loans, the standardized gap was **8.71 percentage points higher** for new businesses (95% bootstrap CI 6.85–10.57). In the 48-month check, the 95% interval for the standardized new-business gap included zero. | [Q3 analysis notebook](notebooks/02_analysis_2.ipynb) |
| Q4 | How accurately can profile fields assumed to be available before approval predict the gross approved amount band in later years? | Random Forest had the highest accuracy (**54.07%**, macro-F1 0.5172). The decision tree had the highest macro-F1 (**0.5284**, accuracy 53.54%). The majority-class baseline achieved 30.80% accuracy and 0.1570 macro-F1. | Across 16,583 approvals in 2011–2014, Random Forest recall was 73.12% below USD 50,000, 27.62% in the middle band, and 57.75% above USD 150,000. | [Q4 modeling notebook](notebooks/03_ml_question_2.ipynb) |

## How to Run the Project

### 1. Prepare the Environment

Install Miniconda or Anaconda and open a terminal with `conda` available (on WSL, use Anaconda Prompt). Navigate to the project root, which contains `environment.yml`:

```powershell
cd /mnt/c/UongMilo-LoanOrNot
```

If your copy is in a different location, adjust the path above. Create and activate the project's Conda environment:

```powershell
conda env create -f environment.yml
conda activate p4ds-finalproject
```

The environment file specifies Python and the dependencies for data processing, visualization, and machine learning. Environment creation requires internet access to download the packages.

### 2. Prepare the Dataset

Ensure `SBAnational.csv` is located at `data/raw/SBAnational.csv`. If it is missing, download and extract it from the [Kaggle dataset page](https://www.kaggle.com/datasets/mirbektoktogaraev/should-this-loan-be-approved-or-denied), then place the CSV in `data/raw/`.

### 3. Launch JupyterLab

With the environment activated, run this command from the project root:

```powershell
jupyter lab
```

Open the local URL printed in the terminal if JupyterLab does not open automatically in your browser. Select the Python kernel belonging to `p4ds-finalproject`. If it is unavailable, register it from the activated environment and refresh JupyterLab:

```powershell
python -m ipykernel install --user --name p4ds-finalproject --display-name "Python (p4ds-finalproject)"
```

### 4. Run the Notebooks

Start with [`01_collection_exploration.ipynb`](notebooks/01_collection_exploration.ipynb) for data exploration and preparation. The [Task Breakdown](#task-breakdown) links to the analysis or modeling notebook for each question.

Q3 and Q4 each read `data/raw/SBAnational.csv` directly. Open each notebook in JupyterLab and select **Run > Run All Cells**.

- **Q3** builds the FY 2001–2009 analysis sample and exports it to `data/processed/a3_loans.csv`. [Q3 analysis notebook](notebooks/02_analysis_2.ipynb)
- **Q4** exports the eligible loans from calendar years 1987–2014 to `data/processed/q4_loans.csv`. Each tuning fold fits on up to 120,000 earlier approvals and scores all loans in its validation years. The final models train on all eligible 1987–2010 approvals and are tested on 2011–2014 approvals. [Q4 modeling notebook](notebooks/03_ml_question_2.ipynb)

### 5. End the Session

Stop the JupyterLab server with `Ctrl+C` in the terminal and confirm shutdown if prompted. Then deactivate the environment:

```powershell
conda deactivate
```
