# Final Project
    Course: CSC17104 - Programming for Data Science
    Group name: UongMilo

[GitHub repository](https://github.com/NgThanhDat-ne/UongMilo-LoanOrNot)

## Table of Contents

- [Final Project](#final-project)
  - [Table of Contents](#table-of-contents)
  - [Group Members](#group-members)
  - [Question Ownership](#question-ownership)
  - [Task Breakdown](#task-breakdown)
  - [Dataset Description](#dataset-description)
    - [Dataset Overview](#dataset-overview)
    - [Source and License](#source-and-license)
    - [Related Public Notebooks](#related-public-notebooks)
  - [Question List and Key Findings](#question-list-and-key-findings)
  - [How to Run the Project](#how-to-run-the-project)
    - [1. Download the Datasets](#1-download-the-datasets)
    - [2. Repository Structure](#2-repository-structure)
    - [3. Prepare the Environment](#3-prepare-the-environment)
    - [4. Prepare the Data Directories](#4-prepare-the-data-directories)
    - [5. Launch Jupyter Notebook](#5-launch-jupyter-notebook)
    - [6. Run the Notebooks](#6-run-the-notebooks)
    - [7. End the Session](#7-end-the-session)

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
| Data exploration | Explore data quality and prepare the dataset for analysis. | Duy Nhất | Exploration notebook and cleaned dataset | Done |
| Q1 analysis | Link loans to state unemployment data by disbursement year and compare charge-off rates between years of rising and falling unemployment within the same state, accounting for industry and loan term. | Duy Nhất | [`02_analysis_1.ipynb`](notebooks/02_analysis_1.ipynb) | Done |
| Q2 modeling | Estimate gross principal charged off within 36 months of approval using approval-time information, compare against a simple baseline with a time-based split and sufficient follow-up, and examine prediction errors by loan group. | Duy Nhất | [`03_ml_question_1.ipynb`](notebooks/03_ml_question_1.ipynb) | Done |
| Q3 analysis | Estimate franchise–independent charge-off rate gaps by business status, standardize rates to a common mix of approval periods, amount bands and industries, and report bootstrap intervals and sensitivity checks. | Thành Đạt | [`02_analysis_2.ipynb`](notebooks/02_analysis_2.ipynb) | Done |
| Q4 modeling | Classify the gross approved amount into three bands using seven profile fields assumed to be available before approval. Tune Random Forest and a decision tree on earlier years and compare them with a majority-class baseline on 2011–2014 approvals. | Thành Đạt | [`03_ml_question_2.ipynb`](notebooks/03_ml_question_2.ipynb) | Done |
| Q5 analysis | Compare the SBA guarantee share (`SBA_Appv / GrAppv`) between new and established businesses within the same approval fiscal year and loan-size band. Report group sizes, bootstrap intervals and sensitivity checks for small groups and loan program flags. | Mạnh Đạt | [`02_analysis_3.ipynb`](notebooks/02_analysis_3.ipynb) | Done |
| Q6 modeling | Predict days from approval to recorded disbursement using approval-time information. Select the model with three time-based cross-validation folds, compare it against a median baseline on 2010–2014 approvals, examine prediction errors by loan group, and interpret the model with permutation importance. | Mạnh Đạt | [`03_ml_question_3.ipynb`](notebooks/03_ml_question_3.ipynb) | Done |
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

**Relation to Q3.** In the group's review, about 20 notebooks used `FranchiseCode` and `NewExist`, commonly as classification inputs or for separate comparisons of default rates. Q3 estimates the franchise–independent charge-off rate gap separately for new and existing businesses. It compares those gaps using a common mix of approval periods, approved amount bands and industries, and reports bootstrap confidence intervals. [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model) · [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project)

**Relation to Q4.** The group's review of *Train Model: How Much to Approve?* found that it predicts the guaranteed amount (`SBA_Appv`) for Oklahoma loans using Random Forest regression and a random split. Q4 predicts three bands of the gross amount approved by the bank (`GrAppv`) for eligible National SBA loans and tests on later approval years. It excludes `SBA_Appv` from the predictors because the guarantee is tied to the approved amount. The dataset lacks field-level timestamps, so availability of the seven profile fields at application review is an assumption. [Train Model: How Much to Approve?](https://www.kaggle.com/code/felixcor/train-model-how-much-to-approve)

For Q5 and Q6, we inspected the relevant source cells of four public SBA notebooks on November 21, 2026, using Kaggle's public notebook API. This targeted review covers the examples below; it does not establish that no other notebook addresses these questions.

**Relation to Q5.** [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model) creates `Portion_SBA_Bank = SBA_Appv / GrAppv` as a feature for default classification. It also plots counts of new and existing businesses by approval fiscal year, but those counts do not compare guarantee shares. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) similarly constructs `ratio_sba_gr` from the two approved amounts for classifying `MIS_Status`. These examples provide references for defining the ratio. Q5 instead treats guarantee share as the quantity to compare between business types within the same fiscal year and loan-size band, with group sizes reported alongside the differences. This is a descriptive comparison; it does not establish that business age causes a difference in guarantees. Any reused preprocessing approach will be cited where used.

**Relation to Q6.** [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project) calculates `DaysToDisbursement` from `DisbursementDate - ApprovalDate`, converts it to days, and removes negative intervals. It uses this variable as an input to `MIS_Status` classification with a random train/test split. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) also creates this interval, named `disbursement_term`, as a classification feature; its preprocessing fills missing disbursement dates with approval dates. For Q6, that would create artificial zero-day target values, so Q6 counts and excludes missing and inconsistent dates instead. [Dataset Exploration](https://www.kaggle.com/code/islandemiaj/dataset-exploration) demonstrates an out-of-time holdout based on approval dates, but uses a different SBA dataset and a loan-status classification target. Q6 instead predicts the interval itself using only approval-time information, compares with a median baseline on later approval years, and reports errors in days across loan groups. These notebooks inform the preparation and evaluation plan; they do not provide results for Q6.

## Question List and Key Findings

| Question ID | Research Question | Key Findings | Related Notebook |
| --- | --- | --- | --- |
| Q1 | How do charge-off rates differ between years of rising and falling unemployment within the same state after accounting for industry and loan term? | Standardized charge-off rates were 22.67% in rising-unemployment years and 25.53% in falling-unemployment years (difference −2.86 percentage points, 95% bootstrap CI −5.47 to −0.56 percentage points). | [Analysis 1](notebooks/02_analysis_1.ipynb) |
| Q2 | How accurately can data available at SBA loan approval predict the gross principal charged off within 36 months, and which loan groups have the largest errors? | Histogram-Based Gradient Boosting achieved the lowest test RMSE of USD 28,120.69, a 0.29% improvement over the mean baseline. RMSE was highest for loans over USD 500,000, in Transportation and Warehousing, and for existing businesses. | [Machine learning 1](notebooks/03_ml_question_1.ipynb) |
| Q3 | How did the franchise–independent charge-off rate gap differ between new and existing businesses for loans approved in FY 2001–2009? | The standardized franchise–independent gap was **+1.97 percentage points** for new businesses and **−6.74 points** for existing businesses. The gap was higher for new businesses in every approval period and amount band. The 95% interval for the difference between gaps was above zero in 7 of 15 reported industries.<br>The full sample included 490,279 loans. Across 66 strata with 351,634 loans, the standardized gap was **8.71 percentage points higher** for new businesses (95% bootstrap CI 6.85–10.57). In the 48-month check, the 95% interval for the standardized new-business gap included zero. | [Analysis 2](notebooks/02_analysis_2.ipynb) |
| Q4 | How accurately can profile fields assumed to be available before approval predict the gross approved amount band in later years? | Random Forest had the highest accuracy (**54.07%**, macro-F1 0.5172). The decision tree had the highest macro-F1 (**0.5284**, accuracy 53.54%). The majority-class baseline achieved 30.80% accuracy and 0.1570 macro-F1.<br>Across 16,583 approvals in 2011–2014, Random Forest recall was 73.12% below USD 50,000, 27.62% in the middle band, and 57.75% above USD 150,000. | [Machine Learning 2](notebooks/03_ml_question_2.ipynb) |
| Q5 | How does the SBA guarantee share differ by business type within fiscal year and loan size? | Weighted mean guarantee shares were 73.53% for new businesses and 69.87% for established businesses, a gap of **+3.66 percentage points** (95% bootstrap CI +3.61 to +3.72). The gap was concentrated in loans up to USD 150,000 (+5.67 and +5.33 points in the two smallest size bands) and stayed within ±0.5 points for larger loans. New businesses had a higher mean in 126 of 197 comparable strata.<br>Comparing loans with the same `RevLineCr` and `LowDoc` program flags reduced the gap to **+1.07 points**, so about 70% of it coincides with program mix. The comparison is descriptive, not causal.<br>The main comparison covers 897,959 loans in strata containing both types. Each stratum is weighted by its combined loan count. The analysis groups the 18 records labeled `1976A` with fiscal year 1976. | [Analysis 3](notebooks/02_analysis_3.ipynb) |
| Q6 | How accurately can approval-time information predict days to recorded disbursement? | Gradient boosting had the lowest mean MAE (33.99 days) among 15 candidates across three time-based cross-validation folds covering 2004–2009 approvals. On 32,670 eligible approvals in 2010–2014, it achieved an MAE of **45.62 days**, 4.95 days lower than the reference baseline (**50.57 days**), which predicts the 36-day median from the last five training years.<br>Loans above USD 1 million had the highest MAE by loan size (**54.08 days**, 1,851 loans). Among known two-digit industry groups with at least 100 holdout loans, NAICS 49 had the highest MAE (**54.97 days**, 108 loans). The 2,002 loans delayed by more than 180 days (about 6%) accounted for 40.1% of the total absolute error.<br>In permutation importance on 2008–2009 validation loans, the model relied most on the guarantee share (+3.86 days of MAE when shuffled) and the guaranteed amount (+2.29 days). | [Machine Learning 3](notebooks/03_ml_question_3.ipynb) |

## How to Run the Project

### 1. Download the Datasets

- Our dataset we use in this project is available at:
  1. `SBAnational.csv`: It can be downloaded at [Kaggle dataset page](https://www.kaggle.com/datasets/mirbektoktogaraev/should-this-loan-be-approved-or-denied). After extracting zip file, you get a PDF file which is a paper decribing the dataset and **a CSV file** which is the dataset we use.
  2. `staadata.xlsx`: It can be dowloaded directly at [BLS Local Area Unemployment Statistics data](https://www.bls.gov/lau/staadata.zip) or through [BLS Page](https://www.bls.gov/lau/rdscnp16.htm) (sequetially Statewide Data → Annual Average Series → ZIP for downloading). After extracting zip file, you get **an xlsx file** that the second dataset we use for Q1.
  3. `eda.parquet`: It is the result after running the [Collection and Exploration notebook](notebooks/01_collection_exploration.ipynb) or if you want to skip this stage, the file is available at [Google Drive](https://drive.google.com/file/d/1nI_7U69it4_UPpOeLwoJnEMLBdj9Uysd/view?usp=sharing).

- These dataset file should be placed in the correct place in the codebase as below decription to be able to run the project.

### 2. Repository Structure

```text
UongMilo-LoanOrNot/                        # Project root
├── data/                                  # Raw and processed datasets
│   ├── processed/                         
│   │   └── eda.parquet                    # Prepared SBA loan data used by Q1, Q2, Q5, and Q6
│   └── raw/                               
│       ├── SBAnational.csv                # National SBA loan dataset
│       └── staadata.xlsx                  # BLS annual state unemployment data used by Q1
├── notebooks/                             
│   ├── 01_collection_exploration.ipynb    # SBA data exploration, quality checks, and Parquet export
│   ├── 02_analysis_1.ipynb                # Q1 analysis of charge-offs and unemployment trends
│   ├── 02_analysis_2.ipynb                # Q3 franchise charge-off analysis
│   ├── 02_analysis_3.ipynb                # Q5 SBA guarantee share analysis
│   ├── 03_ml_question_1.ipynb             # Q2 model for charge-off amounts within 36 months
│   ├── 03_ml_question_2.ipynb             # Q4 model for gross approved loan amount bands
│   └── 03_ml_question_3.ipynb             # Q6 model for time to disbursement
├── src/                                   # Python helper modules imported by the notebooks
├── .gitignore                             
├── environment.yml                        # Conda environment and project dependencies
├── LLM_USAGE.md                           # Record of LLM use in the project
└── README.md                              # Project overview and run instructions
```

### 3. Prepare the Environment

Install Miniconda or Anaconda and open a terminal with `conda` available. On Windows, you can use Anaconda Prompt. If you use WSL, run these commands in your WSL shell with Conda installed there.

From the project root, where `environment.yml` is located, create and activate the environment.

```
conda env create -f environment.yml
conda activate p4ds-finalproject
```

If the environment already exists, update it with `conda env update -f environment.yml` from the project root, then activate it.

### 4. Prepare the Data Directories

Create `data/raw/` and `data/processed/` under the project root if they are missing. Place the SBA CSV at `data/raw/SBAnational.csv` and the Q1 workbook at `data/raw/staadata.xlsx`.

### 5. Launch Jupyter Notebook

With `p4ds-finalproject` active, run this command from the project root.

```
jupyter notebook
```

If the browser does not open automatically, open the local URL printed in the terminal. [Jupyter Notebook documentation](https://jupyter-notebook.readthedocs.io/en/stable/notebook.html#starting-the-notebook-server)


### 6. Run the Notebooks

Open the files from the `notebooks/` folder in Jupyter Notebook and choose **Run All Cells** in each notebook.

Run [`01_collection_exploration.ipynb`](notebooks/01_collection_exploration.ipynb) first to prepare `data/processed/eda.parquet` from `data/raw/SBAnational.csv` and explore data. If you downloaded the prepared Parquet file in step 1, place it in `data/processed/` and skip the exploration notebook.

Run the question notebooks in any order once their required inputs are available.

| Question | Notebook | Required inputs | Purpose |
| --- | --- | --- | --- |
| Q1 | [`02_analysis_1.ipynb`](notebooks/02_analysis_1.ipynb) | `eda.parquet`, `staadata.xlsx` | Compare charge-off rates in years of rising and falling unemployment |
| Q2 | [`03_ml_question_1.ipynb`](notebooks/03_ml_question_1.ipynb) | `eda.parquet` | Predict the principal charged off within 36 months |
| Q3 | [`02_analysis_2.ipynb`](notebooks/02_analysis_2.ipynb) | `SBAnational.csv` | Compare franchise and independent loan charge-off rates by business status |
| Q4 | [`03_ml_question_2.ipynb`](notebooks/03_ml_question_2.ipynb) | `SBAnational.csv` | Predict the gross approved loan amount band |
| Q5 | [`02_analysis_3.ipynb`](notebooks/02_analysis_3.ipynb) | `eda.parquet` | Compare SBA guarantee shares by business type |
| Q6 | [`03_ml_question_3.ipynb`](notebooks/03_ml_question_3.ipynb) | `eda.parquet` | Predict days from loan approval to recorded disbursement |

Q3 and Q4 also export `a3_loans.csv` and `q4_loans.csv`, respectively, to `data/processed/`.

### 7. End the Session

Stop the Jupyter Notebook server with `Ctrl+C` in the terminal and confirm shutdown if prompted. Then deactivate the environment.

```
conda deactivate
```
