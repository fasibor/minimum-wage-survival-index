
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

import streamlit as st
import pandas as pd
import plotly.express as px
import string
import pycountry

# --------------------------------------------------
# Page configuration (theme via config.toml)
# --------------------------------------------------
st.set_page_config(
    page_title="Minimum Wage Survival Index",
    layout="wide"
)

# --------------------------------------------------
# Load data
# --------------------------------------------------
DATA_PATH = DATA_PATH = "survival_index_final.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# --------------------------------------------------
# Safety check
# --------------------------------------------------
required_columns = [
    "country", "continent",
    "monthly_wage_usd", "estimated_monthly_cost_usd",
    "survival_index", "survival_category"
]

missing = [c for c in required_columns if c not in df.columns]
if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

# --------------------------------------------------
# Helpers
# --------------------------------------------------
def title_case(text):
    return string.capwords(text)

def country_to_iso3(name):
    try:
        return pycountry.countries.lookup(name).alpha_3
    except:
        return None

df["iso3"] = df["country"].apply(country_to_iso3)
df = df.dropna(subset=["iso3"])

# --------------------------------------------------
# Sidebar filters (modern + extended)
# --------------------------------------------------
st.sidebar.header("🔎 Filters")

continent_choice = st.sidebar.selectbox(
    "Continent",
    ["All"] + sorted(df["continent"].unique())
)

category_choice = st.sidebar.selectbox(
    "Survival Category",
    ["All"] + sorted(df["survival_category"].unique())
)

survival_range = st.sidebar.slider(
    "Survival Index Range",
    float(df["survival_index"].min()),
    float(df["survival_index"].max()),
    (
        float(df["survival_index"].min()),
        float(df["survival_index"].max())
    )
)

wage_range = st.sidebar.slider(
    "Monthly Minimum Wage (USD)",
    float(df["monthly_wage_usd"].min()),
    float(df["monthly_wage_usd"].max()),
    (
        float(df["monthly_wage_usd"].min()),
        float(df["monthly_wage_usd"].max())
    )
)

cost_range = st.sidebar.slider(
    "Estimated Monthly Cost (USD)",
    float(df["estimated_monthly_cost_usd"].min()),
    float(df["estimated_monthly_cost_usd"].max()),
    (
        float(df["estimated_monthly_cost_usd"].min()),
        float(df["estimated_monthly_cost_usd"].max())
    )
)

# --------------------------------------------------
# Apply filters
# --------------------------------------------------
df_filtered = df.copy()

if continent_choice != "All":
    df_filtered = df_filtered[df_filtered["continent"] == continent_choice]

if category_choice != "All":
    df_filtered = df_filtered[df_filtered["survival_category"] == category_choice]

df_filtered = df_filtered[
    (df_filtered["survival_index"].between(*survival_range)) &
    (df_filtered["monthly_wage_usd"].between(*wage_range)) &
    (df_filtered["estimated_monthly_cost_usd"].between(*cost_range))
]

# --------------------------------------------------
# KPIs
# --------------------------------------------------
st.title("🌍 Minimum Wage vs Cost of Living — Survival Index")
st.info("This dashboard supports Light and Dark mode. Use the top-right menu to switch themes.")



k1, k2, k3, k4, k5 = st.columns(5)

best = df_filtered.loc[df_filtered["survival_index"].idxmax()]
worst = df_filtered.loc[df_filtered["survival_index"].idxmin()]

below_pct = (df_filtered["survival_index"] < 1).mean() * 100

k1.metric("Countries Analyzed", len(df_filtered))
k2.metric("Median Survival Index", round(df_filtered["survival_index"].median(), 2))
k3.metric("Best Country", title_case(best["country"]))
k4.metric("Worst Country", title_case(worst["country"]))
k5.metric("Unlivable Wage Share", f"{below_pct:.1f}%")

# --------------------------------------------------
# Global Auto Insight
# --------------------------------------------------
st.subheader("📌 Global Insight")

if below_pct > 60:
    st.error("Most countries cannot meet basic living costs on minimum wage.")
elif below_pct > 40:
    st.warning("A significant share of countries face wage affordability challenges.")
else:
    st.success("Minimum wages meet basic living costs in many countries.")

# ==================================================
# 🗺 Bubble Map (REPLACEMENT for choropleth)
# ==================================================
st.subheader("🗺 Global Survival Index")

fig_map = px.scatter_geo(
    df_filtered,
    locations="iso3",
    size="survival_index",
    color="survival_category",
    hover_name=df_filtered["country"].apply(title_case),
    hover_data={
        "survival_index": ":.2f",
        "monthly_wage_usd": ":$.0f",
        "estimated_monthly_cost_usd": ":$.0f"
    },
    size_max=45,
    projection="natural earth",
    color_discrete_sequence=px.colors.qualitative.Safe
)

fig_map.update_layout(
    height=700,
    margin=dict(l=0, r=0, t=40, b=0),
    title="Global Wage Affordability (Bubble Size = Survival Index)"
)

st.plotly_chart(fig_map, use_container_width=True)

# 🧠 Auto insight for map
median_si = df_filtered["survival_index"].median()
high_share = (df_filtered["survival_index"] > median_si).mean() * 100

st.caption(
    f"Bubble size reflects wage affordability. Only **{high_share:.1f}%** of countries "
    f"exceed the median Survival Index of **{median_si:.2f}**, highlighting global imbalance."
)

# ==================================================
# Survival Index Distribution
# ==================================================
st.subheader("📊 Survival Index Distribution")

fig_hist = px.histogram(
    df_filtered,
    x="survival_index",
    nbins=20,
    labels={"survival_index": "Survival Index"}
)
fig_hist.add_vline(x=1, line_dash="dash")

st.plotly_chart(fig_hist, use_container_width=True)

st.caption(
    "Most countries cluster below the affordability threshold (Survival Index = 1)."
)

# ==================================================
# Countries by Survival Category (Descending)
# ==================================================
st.subheader("🏷 Countries by Survival Category")

cat_counts = (
    df_filtered["survival_category"]
    .value_counts()
    .sort_values(ascending=True)
    .reset_index()
)
cat_counts.columns = ["Survival Category", "Number of Countries"]

fig_cat = px.bar(
    cat_counts,
    x="Number of Countries",
    y="Survival Category",
    orientation="h"
)

st.plotly_chart(fig_cat, use_container_width=True)

st.caption(
    "Lower survival categories dominate, reinforcing widespread affordability challenges."
)

# ==================================================
# Wage vs Cost of Living
# ==================================================
st.subheader("💰 Minimum Wage vs Cost of Living")

fig_scatter = px.scatter(
    df_filtered,
    x="estimated_monthly_cost_usd",
    y="monthly_wage_usd",
    color="continent",
    hover_name=df_filtered["country"].apply(title_case),
    labels={
        "estimated_monthly_cost_usd": "Estimated Monthly Cost (USD)",
        "monthly_wage_usd": "Monthly Minimum Wage (USD)"
    },
    color_discrete_sequence=px.colors.qualitative.Safe
)

max_cost = df_filtered["estimated_monthly_cost_usd"].max()
fig_scatter.add_shape(
    type="line",
    x0=0, y0=0,
    x1=max_cost, y1=max_cost,
    line=dict(dash="dash")
)

st.plotly_chart(fig_scatter, use_container_width=True)

st.caption(
    "Countries below the diagonal line fail to cover living costs with minimum wage."
)

# ==================================================
# Survival Index by Continent (Box Plot)
# ==================================================
st.subheader("🌐 Survival Index by Continent")

fig_box = px.box(
    df_filtered,
    x="continent",
    y="survival_index",
    labels={
        "continent": "Continent",
        "survival_index": "Survival Index"
    }
)
fig_box.add_hline(y=1, line_dash="dash")

st.plotly_chart(fig_box, use_container_width=True)

st.caption(
    "Several continents show consistently low median affordability levels."
)

# ==================================================
# Country Insight
# ==================================================
st.subheader("🧠 Country Insight")

selected_country = st.selectbox(
    "Select a Country",
    sorted(df_filtered["country"].apply(title_case))
)

c = df_filtered[df_filtered["country"].apply(title_case) == selected_country].iloc[0]

st.info(
    f"In **{selected_country}**, the minimum wage covers "
    f"**{c['survival_index']:.2f}×** the estimated cost of living, "
    f"placing it in the **{c['survival_category']}** category."
)

# ==================================================
# Data Table
# ==================================================
st.subheader("📋 Country-Level Data")

table_df = df_filtered.copy()
table_df["country"] = table_df["country"].apply(title_case)

st.dataframe(
    table_df.sort_values("survival_index"),
    use_container_width=True
)
