<picture><source media="(prefers-color-scheme: dark)" srcset="https://nextwork.ai/static/nextwork-logo-paper.svg" /><img src="https://nextwork.ai/static/nextwork-logo-leather.svg" alt="NextWork" width="300" /></picture>

# Audit Retail Revenue with Python

**Project Link:** [View Project](https://nextwork.ai/projects/fa985e42-5b7f-478b-85fa-90fd13ca9450)

**Author:** Gabby Hammond

---

![](https://nextwork.ai/stimulated_silver_silly_moray_eel/uploads/fa985e42-5b7f-478b-85fa-90fd13ca9450_dh9noial)

## Defining the Revenue Integrity Audit

### Why validation matters for business reporting

I'm building  a Python pipeline that cleans retail data and flags risky transactions

## Creating a Reproducible Transaction Dataset

### Setting up the audit environment and source data

In this step, I'm setting up an isolated virtual environment and installing pandas and NumPy inside the activated environment so that I can create the csv files i will use for the analysis.

![Creating a Reproducible Transaction Dataset](https://nextwork.ai/stimulated_silver_silly_moray_eel/uploads/fa985e42-5b7f-478b-85fa-90fd13ca9450_vbn3cb9h)

## Exposing Data Quality Risks Behind the Naive Total

### Calculating revenue before validation

In this step, I'm building  the first revenue calculation from transactions\_raw.csv, count five raw-data issues with boolean checks and export the issue counts to data\_quality\_report.csv

### Using boolean masks to count quality issues

I traced one rule by checking how many nonpositive\_units were in there, rows that matched the rule were marked True while rows that do not match are marked False, the .sum() attached to the condition converts all True outputs to 1 and False to 0.The resulting count means the counted value is the total count of rows with the said issue

![Exposing Data Quality Risks Behind the Naive Total](https://nextwork.ai/stimulated_silver_silly_moray_eel/uploads/fa985e42-5b7f-478b-85fa-90fd13ca9450_uf2wd9r2)

## Cleaning Transactions and Validating Revenue

### Applying cleaning rules and vectorized metrics

In this step, I'm cleaning the analyze transactions.py file so that I can recalculate the revenue from the valid transactions

![Cleaning Transactions and Validating Revenue](https://nextwork.ai/stimulated_silver_silly_moray_eel/uploads/fa985e42-5b7f-478b-85fa-90fd13ca9450_azc99co3)

## Producing Decision-Ready Performance Reports

### Flagging large orders and analyzing segment performance

In this step, I'm flagging transactions at or above the 95th-percentile net-revenue threshold,ranking performance across region, category, and channel and exporting the large-order report, segment report, and executive summary

## Reflecting on the Audit Workflow

### Tools and data analysis concepts applied

The key tools I used include pandas,numpy and pip Key concepts I learnt include percentiles, averages, sums , data cleaning and data validation

### Project timeline and challenge

This project took me approximately 2 hours

### Next steps in the learning journey

I did this project today to build a portfolio
