# Medicaid Expansion and Uninsured Rates

Jiacheng Chen | ECON 5200 | Fall 2026

[Video presentation](https://youtu.be/bKvsE1V8t3Q) · [Live Streamlit dashboard](https://jiacheng-medicaid-expansion.streamlit.app/) · [Peer questions and written replies](https://github.com/JiaCheng0427/econ5200-final-project/issues?q=is%3Aissue)

## Decision and evidence

Should a state health policy office support Medicaid expansion to reduce the uninsured rate? The estimated reduction is 1.177 percentage points (95% confidence interval 0.024 to 2.330). The point estimate clears the one-point threshold, but the interval includes smaller gains. I recommend reviewing the budget and current local evidence before making a commitment.

## Run the dashboard locally

Download the repository or clone it. From its root folder, use a Python 3 environment and run the following commands.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Keep `app.py` and `results.json` together. The app reads the saved estimates. You can run it without rerunning the notebooks. The only external dependency for the dashboard is Streamlit.

## Check the two scenarios

Run `python scenario_check.py` in the repository root with Python 3. This stand-alone check uses the standard library and the full-precision numbers in `results.json`. You can also move the population slider in the live dashboard.

| Population | Estimated number of fewer uninsured residents | 95% interval |
|---:|---:|---:|
| 1,000,000 | 11,771 | 244 to 23,298 |
| 2,000,000 | 23,541 | 488 to 46,595 |

The change in the uninsured rate is measured in percentage points. Multiply it by −population/100 to express the reduction as a count. The negative sign reverses the confidence limits. The simulator assumes the average effect applies to the chosen population and holds the baseline uninsured rate fixed at the comparison group’s 2014–2016 mean.

## Reproduce the analysis

1. Open `milestone2.ipynb` in Google Colab or Jupyter. Use a fresh working directory so the notebook's exports do not overwrite the deployed files. The earlier `Copy_of_final_project_starter.ipynb` contains the preliminary work.
2. For a local notebook environment, install Jupyter, NumPy, pandas (2.2 or later), python-calamine, SciPy, statsmodels, matplotlib and Streamlit. Follow the notebook's setup cells for any additional packages.
3. Run the cells in order. The notebook reads [Census ACS Table HIC-4](https://www2.census.gov/programs-surveys/demo/tables/health-insurance/time-series/acs/hic04_acs.xlsx) and specifies the two groups using KFF expansion records. Keep the historical lists in the notebook. Current expansion status can differ.
4. Confirm a balanced panel of 44 jurisdictions over 2010–2016 (308 rows). The model includes state and year fixed effects, a treatment-by-post interaction beginning in 2014, and standard errors clustered by jurisdiction. The causal interpretation assumes parallel trends without expansion.
5. Compare the output with the archived `results.json`. The coefficient is −1.17707 pp (clustered SE 0.57157). The pre-trend test has p = 0.5081 and the 2012 placebo gives +0.0393 pp. The notebook also reports an event study and an omitted-variable sensitivity calculation. Revisions to the Census workbook can affect future reruns.
