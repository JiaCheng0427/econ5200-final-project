
import json
import streamlit as st

with open("results.json") as f:
    r = json.load(f)

st.set_page_config(
    page_title="Medicaid Expansion",
    layout="wide"
)

st.title("Medicaid Expansion: Policy Simulator")

st.write(r["question"])

st.caption(
    "Difference-in-Differences | 2010-2016 | "
    f'{r["n"]} state-year observations'
)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Estimated effect (pp)",
    f'{r["estimate"]:.3f}'
)

c2.metric(
    "95% confidence interval (pp)",
    f'[{r["ci_low"]:.3f}, {r["ci_high"]:.3f}]'
)

c3.metric(
    "Decision threshold (pp)",
    f'{r["decision_threshold"]:.1f}'
)

st.header("What-if scenario")

population = st.slider(
    "Target state population",
    min_value=100000,
    max_value=10000000,
    value=1000000,
    step=100000,
    key="population"
)

reduction = -r["estimate"] * population / 100
lower = -r["ci_high"] * population / 100
upper = -r["ci_low"] * population / 100

st.metric(
    "Estimated reduction in uninsured residents",
    f"{reduction:,.0f}"
)

st.write(
    f"95% confidence interval: "
    f"{lower:,.0f} to {upper:,.0f} people"
)

st.subheader("Illustrative counterfactual")

baseline = r["baseline"]
with_expansion = baseline + r["estimate"]

st.write(f"Without expansion (assumed): {baseline:.2f}%")
st.write(f"With expansion: {with_expansion:.2f}%")

st.write(
    f'95% confidence interval with expansion: '
    f'{baseline + r["ci_low"]:.2f}% to '
    f'{baseline + r["ci_high"]:.2f}%'
)

st.header("Policy recommendation")

st.write(
    "The point estimate meets the decision threshold, "
    "but the confidence interval includes smaller effects. "
    "The client should consider expansion, "
    "while also reviewing its costs and local conditions."
)

st.warning(
    "This is an illustrative scenario. The baseline is "
    "the comparison-group average after 2014, not an "
    "estimated baseline for a specific state. Applying "
    "the effect to another population is an extrapolation "
    "and assumes the same average policy effect. "
    "Actual effects may differ across states."
)
