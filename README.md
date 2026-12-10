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
| Q3 | How does the difference in charge-off rates between franchise and independent loans compare for new versus existing businesses, and does this difference hold within approval periods, loan-size groups and industries? | Nguyễn Thành Đạt | Non Machine Learning |
| Q4 | Does knowing how a franchise brand's earlier loans turned out help predict whether a new loan from that brand will be charged off, beyond the usual loan and borrower information? Which loans benefit the most? | Nguyễn Thành Đạt | Machine Learning |
| Q5 | Among loans approved in the same fiscal year and loan-size band, how does the SBA guarantee share differ between new and established businesses? | Trần Huỳnh Mạnh Đạt | Non Machine Learning |
| Q6 | Using information available at SBA loan approval, how accurately can a lending operations team predict the number of days until recorded disbursement for loans approved in later years, and which loan groups have the largest prediction errors? | Trần Huỳnh Mạnh Đạt | Machine Learning |

## Task Breakdown

| Task | Description | Assignee | Deliverable | Status |
| --- | --- | --- | --- | --- |
| Data collection | Collect the dataset and document its source. | Whole Team | Raw dataset and source documentation | Done |
| Data exploration | Explore data quality and prepare the dataset for analysis. | Duy Nhất | Exploration notebook and cleaned dataset | Done |
| Q1 analysis | Link loans to state unemployment data by disbursement year and compare charge-off rates between years of rising and falling unemployment within the same state, accounting for industry and loan term. | Duy Nhất | [`02_analysis_1.ipynb`](notebooks/02_analysis_1.ipynb) | Done |
| Q2 modeling | Estimate gross principal charged off within 36 months of approval using approval-time information, compare against a simple baseline with a time-based split and sufficient follow-up, and examine prediction errors by loan group. | Duy Nhất | [`03_ml_question_1.ipynb`](notebooks/03_ml_question_1.ipynb) | Done |
| Q3 analysis | Compare charge-off rates of franchise and independent loans for new and existing businesses, controlling for approval period, loan size and industry. | Thành Đạt | [`02_analysis_2.ipynb`](notebooks/02_analysis_2.ipynb) | To do |
| Q4 modeling | Build and compare models that predict whether a franchise loan will be charged off, with and without the brand's past default record, using a time-based split. | Thành Đạt | [`03_ml_question_2.ipynb`](notebooks/03_ml_question_2.ipynb) | To do |
| Q5 analysis | Compare the SBA guarantee share (`SBA_Appv / GrAppv`) between new and established businesses within the same approval fiscal year and loan-size band, reporting group sizes and differences. | Mạnh Đạt | [`02_analysis_3.ipynb`](notebooks/02_analysis_3.ipynb) | Implemented and run |
| Q6 modeling | Predict days from approval to recorded disbursement using approval-time information, compare against a simple baseline on later approval years, and examine prediction errors by loan group. | Mạnh Đạt | [`03_ml_question_3.ipynb`](notebooks/03_ml_question_3.ipynb) | Implemented and run |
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
| Target variable | `MIS_Status`: `P I F` means paid in full; `CHGOFF` means charged off/defaulted |
| Local target counts | 739,609 paid in full; 157,558 charged off; 1,997 missing outcomes |
| Main analytical purpose | Explore factors associated with loan repayment and predict default risk |

The columns describe several aspects of each loan:

| Information Group | Example Variables |
| --- | --- |
| Borrower and lender | `Name`, `City`, `State`, `Zip`, `Bank`, `BankState` |
| Business characteristics | `NAICS` (industry), `NoEmp`, `NewExist`, `FranchiseCode`, `UrbanRural` |
| Employment impact | `CreateJob`, `RetainedJob` |
| Loan terms and programs | `ApprovalDate`, `ApprovalFY`, `Term` (months), `RevLineCr`, `LowDoc` |
| Financing amounts | `GrAppv` (bank-approved amount), `SBA_Appv` (SBA-guaranteed amount), `DisbursementGross` |
| Repayment and default | `MIS_Status`, `ChgOffDate`, `ChgOffPrinGr`, `BalanceGross` |

These are outcomes of loans already granted, rather than labels for accepted and rejected applications. Predictions therefore estimate repayment risk within the historical lending population. The paper also provides a separate 2,102-record **SBA Case** subset for California businesses in the real estate and rental and leasing sector; this project uses the full National SBA file.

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

**Relation to Q3.** About 20 of these notebooks use `FranchiseCode` and `NewExist`, mostly by turning franchise status into a 0/1 feature for a classifier or by plotting the default rate of each variable separately, for example [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model), [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project) and [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model), which drops `FranchiseCode`. We did not find a notebook that studies how franchise status and business age interact, compares them within approval periods, loan-size groups or industries, or reports confidence intervals or statistical tests for this difference. Q3 focuses on these points. Any preprocessing idea reused from a public notebook will be cited where it is used.

**Relation to Q4.** We did not find a notebook that builds a franchise brand's default history from earlier loans or target-encodes `FranchiseCode`. Most notebooks split the data randomly with `train_test_split`, and several report 97–99% accuracy, for example [SBA LOAN APPROVAL 99%accuracy](https://www.kaggle.com/code/vaishnavkrishnap/sba-loan-approval-99-accuracy) and [Log regression(97%) and Neural network model (99%)](https://www.kaggle.com/code/fabiorods/log-regression-97-and-neural-network-model-99). The closest work is [Dataset Exploration](https://www.kaggle.com/code/islandemiaj/dataset-exploration), which uses an out-of-time holdout, but on a different SBA dataset (with `FranchiseName`, loans from 2009 onward) and with the brand encoded as an ordinary category. Q4 differs in three ways: it computes each brand's history using only loans and charge-offs known before the approval date, it splits training and test data by time, and it excludes outcome columns and uses metrics suited to imbalanced classes.

For Q5 and Q6, we inspected the relevant source cells of four public SBA notebooks on November 21, 2026, using Kaggle's public notebook API. This targeted review covers the examples below; it does not establish that no other notebook addresses these questions.

**Relation to Q5.** [Complete EDA + Model](https://www.kaggle.com/code/farrasalyafi/complete-eda-model) creates `Portion_SBA_Bank = SBA_Appv / GrAppv` as a feature for default classification. It also plots counts of new and existing businesses by approval fiscal year, but those counts do not compare guarantee shares. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) similarly constructs `ratio_sba_gr` from the two approved amounts for classifying `MIS_Status`. These examples provide references for defining the ratio. Q5 instead treats guarantee share as the quantity to compare between business types within the same fiscal year and loan-size band, with group sizes reported alongside the differences. This is a descriptive comparison; it does not establish that business age causes a difference in guarantees. Any reused preprocessing approach will be cited where used.

**Relation to Q6.** [Loan Machine Learning project](https://www.kaggle.com/code/sondosamromahmod/loan-machine-learning-project) calculates `DaysToDisbursement` from `DisbursementDate - ApprovalDate`, converts it to days, and removes negative intervals. It uses this variable as an input to `MIS_Status` classification with a random train/test split. [#001 LGBM Baseline Model](https://www.kaggle.com/code/acchiko/001-lgbm-baseline-model) also creates this interval, named `disbursement_term`, as a classification feature; its preprocessing fills missing disbursement dates with approval dates. For Q6, that would create artificial zero-day target values, so we will assess missing and inconsistent dates separately. [Dataset Exploration](https://www.kaggle.com/code/islandemiaj/dataset-exploration) demonstrates an out-of-time holdout based on approval dates, but uses a different SBA dataset and a loan-status classification target. Q6 will instead predict the interval itself using only approval-time information, compare with a simple baseline on later approval years, and report errors in days across loan groups. These notebooks inform the preparation and evaluation plan; they do not provide results for Q6.

## Question List and Key Findings

| Question ID | Research Question | Key Findings | Related Notebook |
| --- | --- | --- | --- | --- |
| Q1 | How do charge-off rates differ between years of rising and falling unemployment within the same state after accounting for industry and loan term? | Normalized charge-off rates were 22.67% in rising-unemployment years and 25.53% in falling-unemployment years (difference −2.86 percentage points, 95% bootstrap CI −5.47 to −0.56 percentage points). | [Analysis](notebooks/02_analysis_1.ipynb) |
| Q2 | How accurately can data available at SBA loan approval predict the gross principal charged off within 36 months, and which loan groups have the largest errors? | Histogram-Based Gradient Boosting achieved the lowest test RMSE of USD 28,120.69, a 0.29% improvement over the mean baseline. RMSE was highest for loans over USD 500,000, in Transportation and Warehousing, and for existing businesses. | [Machine learning](notebooks/03_ml_question_1.ipynb) |
| Q3 | TBD | Pending analysis | TBD: evaluation metrics and baseline comparison | [Machine learning](notebooks/03_ml_question.ipynb) |
| Q5 | How does the SBA guarantee share differ by business type within fiscal year and loan size? | Weighted mean guarantee shares were 73.53% for new businesses and 69.87% for established businesses, a gap of +3.66 percentage points. New businesses had a higher mean in 126 of 197 comparable strata. | 897,959 loans in strata containing both types. Each stratum is weighted by its combined loan count. The analysis groups the 18 records labeled `1976A` with fiscal year 1976. | [Q5 analysis](notebooks/02_analysis_3.ipynb) |
| Q6 | How accurately can approval-time information predict days to recorded disbursement? | On 32,670 eligible approvals in 2010–2014, linear regression had an MAE of 77.13 days. Predicting the training median of 61 days gave a lower MAE of 63.75 days. | By size, approvals above $1 million had the largest linear-model MAE (169.56 days, 1,851 loans). Among known two-digit industry prefixes with at least 100 loans, NAICS 62 had the largest MAE (87.79 days, 3,112 loans). | [Q6 evaluation](notebooks/03_ml_question_3.ipynb) |

## How to Run the Project

### 1. Download the Datasets

- Our dataset we use in this project is available at:
  1. `SBAnational.csv`: It can be downloaded at [Kaggle dataset page](https://www.kaggle.com/datasets/mirbektoktogaraev/should-this-loan-be-approved-or-denied). After extracting zip file, you get a PDF file which is a paper decribing the dataset and **a CSV file** which is the dataset we use.
  2. `staadata.xlsx`: It can be dowloaded directly at [BLS Local Area Unemployment Statistics data](https://www.bls.gov/lau/staadata.zip) or through [BLS Page](https://www.bls.gov/lau/rdscnp16.htm) (sequetially Statewide Data → Annual Average Series → ZIP for downloading). After extracting zip file, you get **an xlsx file** that the second dataset we use for Q1.
  3. `eda.parquet`: It is the result after running the [Collection and Exploration notebook](notebook/01_collection_exploration.ipynb) or if you want to skip this stage, the file is available at [Google Drive](https://drive.google.com/file/d/1nI_7U69it4_UPpOeLwoJnEMLBdj9Uysd/view?usp=sharing).

- These dataset file should be placed in the correct place in the codebase as below decription to be able to run the project.

### 2. Repository Structure

```text
UongMilo-LoanOrNot/                        # Project root
├── data/                                  # Raw and processed datasets
│   ├── processed/                         
│   │   └── eda.parquet                    # Prepared SBA loan data used by Q1 and Q2
│   └── raw/                               
│       ├── SBAnational.csv                # National SBA loan dataset
│       └── staadata.xlsx                  # BLS annual state unemployment data used by Q1
├── notebooks/                             
│   ├── 01_collection_exploration.ipynb    # Initial SBA data exploration and quality checks
│   ├── 01_collection_exploration_1.ipynb  # Further exploration and preparation of eda.parquet
│   ├── 02_analysis_1.ipynb                # Q1 analysis of charge-offs and unemployment trends
│   ├── 02_analysis_2.ipynb                # Q3 franchise charge-off analysis (placeholder)
│   ├── 02_analysis_3.ipynb                # Q5 SBA guarantee share analysis (placeholder)
│   ├── 03_ml_question_1.ipynb             # Q2 model for charge-off amounts within 36 months
│   ├── 03_ml_question_2.ipynb             # Q4 model using franchise charge-off history (placeholder)
│   └── 03_ml_question_3.ipynb             # Q6 model for time to disbursement (placeholder)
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

Open each notebook and choose **Run All Cells**. Run the exploration notebook first to generate `data/processed/eda.parquet`. Once that file is available, you can run Q1 and Q2 independently.

| Step | Notebook | Purpose |
| --- | --- | --- |
| 1 | [`01_collection_exploration_1.ipynb`](notebooks/01_collection_exploration_1.ipynb) | Prepare the SBA data and write `eda.parquet` |
| 2 | [`02_analysis_1.ipynb`](notebooks/02_analysis_1.ipynb) | Run the Q1 analysis using `eda.parquet` and `staadata.xlsx` |
| 2 | [`03_ml_question_1.ipynb`](notebooks/03_ml_question_1.ipynb) | Train and evaluate the Q2 models using `eda.parquet` |

For the initial data overview, see [`01_collection_exploration.ipynb`](notebooks/01_collection_exploration.ipynb). The Q3–Q6 notebooks are currently placeholders.
| Q5 | [Guarantee share by business type](notebooks/02_analysis_3.ipynb) | Loan counts, average shares and percentage-point differences by fiscal year and approved amount band |
| Q6 | [Days to disbursement](notebooks/03_ml_question_3.ipynb) | Later-year model and baseline errors in days, with breakdowns by year, loan size, business type and industry |

### 7. End the Session

Stop the Jupyter Notebook server with `Ctrl+C` in the terminal and confirm shutdown if prompted. Then deactivate the environment.

```
conda deactivate
```
