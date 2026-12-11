import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="India Crude Oil Import Intelligence", layout="wide")

@st.cache_data
def load_data():
    df_clean = pd.read_csv("outputs/india_crude_imports_clean_2019_2025.csv")
    annual = pd.read_csv("outputs/annual_macro_merged_2019_2025.csv")
    decomp = pd.read_csv("outputs/price_volume_decomposition.csv")
    scenarios = pd.read_csv("outputs/scenario_projections_2026_2027.csv")
    return df_clean, annual, decomp, scenarios

df, annual, decomp, scenarios = load_data()

st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Analytical Module", [
    "1. Trade Overview & Expenditure",
    "2. Price Benchmarks & FX Impact",
    "3. Supplier Dynamics & HHI",
    "4. Decomposition & 2026–2027 Scenarios"
])

st.title("India's Crude Oil Import Intelligence (2019–2025)")

if page == "1. Trade Overview & Expenditure":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("7-Year Import Bill (USD)", f"${annual['import_value_usd_bn'].sum():,.2f}B")
    c2.metric("7-Year Volume", f"{annual['quantity_mmt'].sum():,.2f} MMT")
    c3.metric("2025 Import Bill (INR)", f"₹{annual['import_value_inr_lakh_cr'].iloc[-1]:,.2f}L Cr")
    c4.metric("2025 Top Supplier", f"{annual['top_supplier'].iloc[-1]} ({annual['top1_share_pct'].iloc[-1]:.1f}%)")

    fig = go.Figure()
    fig.add_trace(go.Bar(x=annual["year"], y=annual["import_value_usd_bn"], name="Import Bill ($B)", marker_color="#1f77b4"))
    fig.add_trace(go.Scatter(x=annual["year"], y=annual["quantity_mmt"], name="Volume (MMT)", yaxis="y2", mode="lines+markers", line=dict(color="#ff7f0e", width=3)))
    fig.update_layout(title="Annual Import Expenditure ($B) vs. Physical Volume (MMT)", xaxis=dict(dtick=1), yaxis=dict(title="USD Billion"), yaxis2=dict(title="MMT", overlaying="y", side="right"), template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(annual, use_container_width=True)

elif page == "2. Price Benchmarks & FX Impact":
    fig_p = go.Figure()
    fig_p.add_trace(go.Scatter(x=annual["year"], y=annual["brent_usd_bbl"], name="Brent ($/bbl)", mode="lines+markers", line=dict(dash="dash")))
    fig_p.add_trace(go.Scatter(x=annual["year"], y=annual["dubai_usd_bbl"], name="Dubai ($/bbl)", mode="lines+markers", line=dict(dash="dot")))
    fig_p.add_trace(go.Scatter(x=annual["year"], y=annual["est_weighted_usd_per_bbl"], name="India Import Unit Value (Est. $/bbl)", mode="lines+markers", line=dict(width=4, color="#2ca02c")))
    fig_p.update_layout(title="India Weighted Import Unit Value vs. Global Benchmarks", xaxis=dict(dtick=1), yaxis=dict(title="USD / Barrel"), template="plotly_white")
    st.plotly_chart(fig_p, use_container_width=True)

    idx_df = annual[["year", "import_value_usd_bn", "import_value_inr_lakh_cr", "usd_inr"]].copy()
    for c in ["import_value_usd_bn", "import_value_inr_lakh_cr", "usd_inr"]:
        idx_df[c] = (idx_df[c] / idx_df[c].iloc[0]) * 100
    fig_fx = px.line(idx_df, x="year", y=["import_value_usd_bn", "import_value_inr_lakh_cr", "usd_inr"], markers=True, title="Currency Amplification: USD vs. INR Import Bill (2019 = 100)", template="plotly_white")
    fig_fx.update_xaxes(dtick=1)
    st.plotly_chart(fig_fx, use_container_width=True)

elif page == "3. Supplier Dynamics & HHI":
    top6 = df.groupby("partner")["import_value_usd"].sum().nlargest(6).index.tolist()
    df["group"] = np.where(df["partner"].isin(top6), df["partner"], "Others")
    share_df = df.groupby(["year", "group"], as_index=False)["market_share_pct"].sum()
    fig_s = px.area(share_df, x="year", y="market_share_pct", color="group", title="Supplier Market Share Realignment (2019–2025)", template="plotly_white")
    fig_s.update_xaxes(dtick=1)
    st.plotly_chart(fig_s, use_container_width=True)

    fig_hhi = px.line(annual, x="year", y=["top5_share_pct"], markers=True, title="Top-5 Supplier Share (%) & HHI Trend", template="plotly_white")
    fig_hhi.add_bar(x=annual["year"], y=annual["hhi"] / 25, name="HHI (scaled /25)")
    fig_hhi.update_xaxes(dtick=1)
    st.plotly_chart(fig_hhi, use_container_width=True)

elif page == "4. Decomposition & 2026–2027 Scenarios":
    d_plot = decomp.dropna(subset=["total_change_bn"])
    fig_d = go.Figure()
    fig_d.add_trace(go.Bar(x=d_plot["year"], y=d_plot["volume_effect_bn"], name="Volume Effect ($B)"))
    fig_d.add_trace(go.Bar(x=d_plot["year"], y=d_plot["price_effect_bn"], name="Price Effect ($B)"))
    fig_d.add_trace(go.Scatter(x=d_plot["year"], y=d_plot["total_change_bn"], name="Net YoY Change ($B)", mode="lines+markers", line=dict(color="black", width=3)))
    fig_d.update_layout(barmode="relative", title="YoY Import Expenditure Swings: Price vs. Volume ($B)", xaxis=dict(dtick=1), template="plotly_white")
    st.plotly_chart(fig_d, use_container_width=True)

    st.subheader("2026–2027 Expenditure Scenario Projections")
    st.dataframe(scenarios, use_container_width=True)
