import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import date

# ─────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Dyson Ecommerce Intelligence",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────
# CLEAN LIGHT THEME
# ─────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
  html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #F7F6F3; }
  [data-testid="stAppViewContainer"] { background-color: #F7F6F3; }
  [data-testid="stSidebar"] { background-color: #FFFFFF; border-right: 1px solid #E8E4DC; }
  [data-testid="stSidebar"] .block-container { padding: 2rem 1.5rem; }
  .block-container { padding-top: 2rem; padding-bottom: 2rem; }

  .logo-area { display: flex; align-items: center; gap: 10px; margin-bottom: 2rem; padding-bottom: 1.5rem; border-bottom: 1px solid #E8E4DC; }
  .logo-text { font-size: 16px; font-weight: 700; color: #1a1a1a; letter-spacing: -0.02em; }
  .logo-sub { font-size: 11px; color: #999; font-weight: 400; }

  .filter-label { font-size: 10px; font-weight: 600; letter-spacing: 0.08em; color: #999; text-transform: uppercase; margin-bottom: 6px; margin-top: 20px; }

  .page-title { font-size: 26px; font-weight: 700; color: #1a1a1a; letter-spacing: -0.03em; margin-bottom: 2px; }
  .page-sub { font-size: 13px; color: #999; margin-bottom: 24px; }

  .section-label { font-size: 10px; font-weight: 600; letter-spacing: 0.08em; color: #999; text-transform: uppercase; margin: 28px 0 14px; padding-bottom: 8px; border-bottom: 1px solid #E8E4DC; }

  /* Revenue hero card */
  .revenue-hero { background: #2C2C2C; border-radius: 16px; padding: 28px 32px; margin-bottom: 4px; }
  .revenue-hero-label { font-size: 11px; font-weight: 600; letter-spacing: 0.08em; color: #888; text-transform: uppercase; margin-bottom: 8px; }
  .revenue-hero-value { font-size: 48px; font-weight: 700; color: #ffffff; letter-spacing: -0.04em; line-height: 1; margin-bottom: 8px; }
  .revenue-hero-delta-pos { font-size: 13px; font-weight: 500; color: #4ade80; }
  .revenue-hero-delta-neg { font-size: 13px; font-weight: 500; color: #f87171; }

  /* KPI cards */
  .kpi-card { background: #FFFFFF; border: 1px solid #E8E4DC; border-radius: 12px; padding: 18px 20px; }
  .kpi-label { font-size: 10px; font-weight: 600; letter-spacing: 0.07em; color: #aaa; text-transform: uppercase; margin-bottom: 6px; }
  .kpi-value { font-size: 24px; font-weight: 700; color: #1a1a1a; letter-spacing: -0.02em; line-height: 1; margin-bottom: 6px; }
  .kpi-delta-pos { font-size: 11px; font-weight: 500; color: #16a34a; }
  .kpi-delta-neg { font-size: 11px; font-weight: 500; color: #dc2626; }
  .kpi-benchmark { font-size: 10px; color: #bbb; margin-top: 4px; }

  /* NPS card */
  .nps-card { background: #FFFFFF; border: 1px solid #E8E4DC; border-radius: 12px; padding: 20px; }
  .nps-row { display: flex; justify-content: space-between; gap: 8px; margin-top: 12px; }
  .nps-segment { flex: 1; text-align: center; padding: 12px 8px; border-radius: 8px; }
  .nps-promoter { background: #f0fdf4; }
  .nps-passive { background: #fefce8; }
  .nps-detractor { background: #fef2f2; }
  .nps-emoji { font-size: 22px; margin-bottom: 4px; }
  .nps-pct { font-size: 20px; font-weight: 700; letter-spacing: -0.02em; }
  .nps-pct-promoter { color: #16a34a; }
  .nps-pct-passive { color: #ca8a04; }
  .nps-pct-detractor { color: #dc2626; }
  .nps-name { font-size: 10px; font-weight: 600; color: #999; letter-spacing: 0.05em; text-transform: uppercase; margin-top: 2px; }

  /* Flag legend */
  .flag-legend { margin-top: 12px; padding: 10px 14px; background: #F7F6F3; border-radius: 8px; font-size: 11px; color: #777; line-height: 1.9; }

  div[data-testid="stMetric"] { display: none !important; }
  .stSelectbox > div > div { border-color: #E8E4DC !important; background: #FAFAFA !important; border-radius: 8px !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# DATA GENERATION
# ─────────────────────────────────────────
np.random.seed(42)

CHANNELS = ["All Channels", "Dyson.com.au", "Harvey Norman", "JB Hi-Fi", "Amazon AU", "David Jones"]
CATEGORIES = ["All Categories", "Vacuums", "Hair Care", "Air Purifiers", "Headphones"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
CURRENT_YEAR = date.today().year
CURRENT_MONTH = date.today().month  # June = 6
YEARS = [str(y) for y in range(2023, CURRENT_YEAR + 1)]

BASE = {
    "Dyson.com.au":  {"rev": 180000, "conv": 4.2, "aov": 520, "bounce": 38, "cart": 22, "promo": 62, "pass_": 24, "det": 14, "stock": 3.1, "roas": 4.8},
    "Harvey Norman": {"rev": 140000, "conv": 3.1, "aov": 480, "bounce": 44, "cart": 28, "promo": 55, "pass_": 27, "det": 18, "stock": 5.2, "roas": 3.9},
    "JB Hi-Fi":      {"rev": 120000, "conv": 2.9, "aov": 460, "bounce": 46, "cart": 30, "promo": 52, "pass_": 29, "det": 19, "stock": 4.8, "roas": 3.5},
    "Amazon AU":     {"rev": 95000,  "conv": 3.8, "aov": 390, "bounce": 35, "cart": 19, "promo": 48, "pass_": 31, "det": 21, "stock": 6.1, "roas": 3.2},
    "David Jones":   {"rev": 75000,  "conv": 2.4, "aov": 610, "bounce": 41, "cart": 25, "promo": 65, "pass_": 22, "det": 13, "stock": 2.8, "roas": 2.9},
}

def noise(x, pct=0.12): return x * (1 + np.random.uniform(-pct, pct))

def gen_channel_data(channel, year_offset=0, month_offset=0):
    channels = list(BASE.keys()) if channel == "All Channels" else [channel]
    py_adj = 1 - year_offset * 0.08
    pm_adj = 1 - month_offset * 0.02
    rows = []
    for i, m in enumerate(MONTHS):
        seasonal = 1 + 0.15 * np.sin((i - 2) * np.pi / 6)
        agg = {k: 0 for k in ["rev", "conv", "aov", "bounce", "cart", "promo", "pass_", "det", "stock", "roas"]}
        for ch in channels:
            b = BASE[ch]
            for k in agg:
                agg[k] += noise(b[k] * seasonal * py_adj * pm_adj, 0.10)
        n = len(channels)
        rows.append({
            "Month": m,
            "Revenue": agg["rev"],
            "Conversion Rate": agg["conv"] / n,
            "AOV": agg["aov"] / n,
            "Bounce Rate": agg["bounce"] / n,
            "Cart Abandonment": agg["cart"] / n,
            "Promoters": min(agg["promo"] / n, 80),
            "Passives": min(agg["pass_"] / n, 35),
            "Detractors": max(agg["det"] / n, 5),
            "Stock Out Rate": agg["stock"] / n,
            "ROAS": agg["roas"] / n,
        })
    return pd.DataFrame(rows)

# ─────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="logo-area"><span style="font-size:22px">🌀</span><div><div class="logo-text">Dyson Intelligence</div><div class="logo-sub">Ecommerce Command Centre</div></div></div>', unsafe_allow_html=True)

    st.markdown('<div class="filter-label">Channel</div>', unsafe_allow_html=True)
    channel = st.selectbox("channel", CHANNELS, label_visibility="collapsed")

    st.markdown('<div class="filter-label">Product Category</div>', unsafe_allow_html=True)
    category = st.selectbox("category", CATEGORIES, label_visibility="collapsed")

    st.markdown('<div class="filter-label">Compare Against</div>', unsafe_allow_html=True)
    compare = st.radio("compare", ["vs Prior Year", "vs Prior Month"], label_visibility="collapsed")

    st.markdown('<div class="filter-label">Year</div>', unsafe_allow_html=True)
    selected_year = st.selectbox("year", YEARS, index=len(YEARS)-1, label_visibility="collapsed")

    # Only show months up to current month if current year selected
    available_months = MONTHS[:CURRENT_MONTH] if int(selected_year) == CURRENT_YEAR else MONTHS
    st.markdown('<div class="filter-label">Month</div>', unsafe_allow_html=True)
    focus_month = st.selectbox("month", available_months, index=len(available_months)-1, label_visibility="collapsed")

    st.markdown('<div style="margin-top:40px; padding-top:16px; border-top:1px solid #E8E4DC; font-size:11px; color:#bbb; line-height:1.7;">Built by <span style="color:#1a1a1a; font-weight:500;">Maria Ostos</span><br>Ecommerce Intelligence Lead<br>Dyson Application · 2025<br><span style="font-size:10px; color:#ddd;">All data is simulated</span></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────
df = gen_channel_data(channel)
df_comp = gen_channel_data(channel, year_offset=1 if compare == "vs Prior Year" else 0, month_offset=1 if compare == "vs Prior Month" else 0)

midx = MONTHS.index(focus_month)
cur = df.iloc[midx]
cmp = df_comp.iloc[midx]

def pct_delta(a, b): return ((a - b) / b) * 100
def delta_html(d, lower_better=False):
    good = d < 0 if lower_better else d > 0
    cls = "kpi-delta-pos" if good else "kpi-delta-neg"
    arrow = "▲" if d > 0 else "▼"
    return f'<span class="{cls}">{arrow} {abs(d):.1f}%</span>'

# ─────────────────────────────────────────
# CHART DEFAULTS
# ─────────────────────────────────────────
BG = "#FFFFFF"
GRID = "#F0EDE8"
FONT = dict(family="Inter", color="#aaa", size=11)
LAYOUT = dict(paper_bgcolor=BG, plot_bgcolor=BG, font=FONT,
              margin=dict(l=0, r=0, t=36, b=0),
              xaxis=dict(gridcolor=GRID, tickfont=dict(size=10), zeroline=False, showline=False),
              yaxis=dict(gridcolor=GRID, tickfont=dict(size=10), zeroline=False, showline=False),
              legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11, color="#888")),
              hoverlabel=dict(bgcolor="#1a1a1a", font_color="#fff", bordercolor="#333"))

DARK = "#2C2C2C"
COMP_COLOR = "#D5D0C8"
DYSON_COPPER = "#C47A3A"
DYSON_GREY = "#4A4F54"
GOOD_GREEN = "#16a34a"
WARN_AMBER = "#d97706"
BAD_RED = "#dc2626"

# ─────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────
st.markdown(f'<div class="page-title">Ecommerce Intelligence</div><div class="page-sub">{channel} · {category} · {focus_month} {selected_year} · {compare}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────
# REVENUE HERO
# ─────────────────────────────────────────
rev_delta = pct_delta(cur["Revenue"], cmp["Revenue"])
rev_cls = "revenue-hero-delta-pos" if rev_delta > 0 else "revenue-hero-delta-neg"
rev_arrow = "▲" if rev_delta > 0 else "▼"
label_comp = "vs PY" if compare == "vs Prior Year" else "vs PM"

col_hero, col_rev_chart = st.columns([1, 2])
with col_hero:
    st.markdown(f"""
    <div class="revenue-hero">
      <div class="revenue-hero-label">Total Revenue · {focus_month} {selected_year}</div>
      <div class="revenue-hero-value">${cur['Revenue']/1000:.0f}K</div>
      <span class="{rev_cls}">{rev_arrow} {abs(rev_delta):.1f}% {label_comp}</span>
      <div style="margin-top:16px; padding-top:16px; border-top:1px solid #333;">
        <div style="font-size:11px; color:#555; margin-bottom:4px;">{label_comp}</div>
        <div style="font-size:22px; font-weight:600; color:#666;">${cmp['Revenue']/1000:.0f}K</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with col_rev_chart:
    fig_rev = go.Figure()
    fig_rev.add_trace(go.Scatter(x=MONTHS, y=df_comp["Revenue"]/1000, name=compare,
        line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
    fig_rev.add_trace(go.Scatter(x=MONTHS, y=df["Revenue"]/1000, name="Current",
        line=dict(color=DYSON_COPPER, width=2.5), mode="lines+markers",
        marker=dict(size=5, color=DYSON_COPPER)))
    fig_rev.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_rev.update_layout(**LAYOUT, title=dict(text="Revenue Trend (AU$K)", font=dict(color="#aaa", size=12), x=0))
    fig_rev.update_yaxes(tickprefix="$", ticksuffix="K")
    st.plotly_chart(fig_rev, use_container_width=True)

# ─────────────────────────────────────────
# KPI ROW
# ─────────────────────────────────────────
st.markdown('<div class="section-label">Performance KPIs</div>', unsafe_allow_html=True)

kpis = [
    ("Conversion Rate", f"{cur['Conversion Rate']:.1f}%", pct_delta(cur['Conversion Rate'], cmp['Conversion Rate']), False, "Healthy: >3.5%"),
    ("Avg Order Value", f"${cur['AOV']:.0f}", pct_delta(cur['AOV'], cmp['AOV']), False, "Healthy: >$450"),
    ("ROAS", f"{cur['ROAS']:.1f}x", pct_delta(cur['ROAS'], cmp['ROAS']), False, "Healthy: >3.5x"),
    ("Stock Out Rate", f"{cur['Stock Out Rate']:.1f}%", pct_delta(cur['Stock Out Rate'], cmp['Stock Out Rate']), True, "Healthy: <4%"),
]

cols = st.columns(4)
for i, (label, value, d, lib, bench) in enumerate(kpis):
    good = d < 0 if lib else d > 0
    delta_cls = "kpi-delta-pos" if good else "kpi-delta-neg"
    arrow = "▲" if d > 0 else "▼"
    with cols[i]:
        st.markdown(f"""
        <div class="kpi-card">
          <div class="kpi-label">{label}</div>
          <div class="kpi-value">{value}</div>
          <span class="{delta_cls}">{arrow} {abs(d):.1f}% {label_comp}</span>
          <div class="kpi-benchmark">{bench}</div>
        </div>
        """, unsafe_allow_html=True)

# ─────────────────────────────────────────
# CONVERSION RATE CHART
# ─────────────────────────────────────────
st.markdown('<div class="section-label">Conversion Rate</div>', unsafe_allow_html=True)
fig_conv = go.Figure()
fig_conv.add_hline(y=3.5, line_dash="dot", line_color=GOOD_GREEN,
    annotation_text="✓ Healthy threshold (3.5%)", annotation_font_color=GOOD_GREEN, annotation_font_size=10)
fig_conv.add_trace(go.Scatter(x=MONTHS, y=df_comp["Conversion Rate"], name=compare,
    line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
fig_conv.add_trace(go.Scatter(x=MONTHS, y=df["Conversion Rate"], name="Current",
    line=dict(color=DYSON_COPPER, width=2.5), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
fig_conv.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
fig_conv.update_layout(**LAYOUT, title=dict(text="Conversion Rate (%)", font=dict(color="#aaa", size=12), x=0))
fig_conv.update_yaxes(ticksuffix="%")
st.plotly_chart(fig_conv, use_container_width=True)

# ─────────────────────────────────────────
# BOUNCE RATE + CART ABANDONMENT (separate)
# ─────────────────────────────────────────
st.markdown('<div class="section-label">Customer Experience Signals</div>', unsafe_allow_html=True)
col_b, col_c = st.columns(2)

with col_b:
    fig_bounce = go.Figure()
    fig_bounce.add_hline(y=45, line_dash="dot", line_color=WARN_AMBER,
        annotation_text="⚠ Watch (45%)", annotation_font_color=WARN_AMBER, annotation_font_size=10)
    fig_bounce.add_hline(y=55, line_dash="dot", line_color=BAD_RED,
        annotation_text="✗ Critical (55%)", annotation_font_color=BAD_RED, annotation_font_size=10)
    fig_bounce.add_trace(go.Scatter(x=MONTHS, y=df_comp["Bounce Rate"], name=compare,
        line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
    fig_bounce.add_trace(go.Scatter(x=MONTHS, y=df["Bounce Rate"], name="Current",
        line=dict(color=DYSON_GREY, width=2.5), mode="lines+markers", marker=dict(size=5, color=DYSON_GREY)))
    fig_bounce.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_bounce.update_layout(**LAYOUT, title=dict(text="Bounce Rate (%) — lower is better", font=dict(color="#aaa", size=12), x=0))
    fig_bounce.update_yaxes(ticksuffix="%")
    st.plotly_chart(fig_bounce, use_container_width=True)

with col_c:
    fig_cart = go.Figure()
    fig_cart.add_hline(y=25, line_dash="dot", line_color=WARN_AMBER,
        annotation_text="⚠ Watch (25%)", annotation_font_color=WARN_AMBER, annotation_font_size=10)
    fig_cart.add_hline(y=35, line_dash="dot", line_color=BAD_RED,
        annotation_text="✗ Critical (35%)", annotation_font_color=BAD_RED, annotation_font_size=10)
    fig_cart.add_trace(go.Scatter(x=MONTHS, y=df_comp["Cart Abandonment"], name=compare,
        line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
    fig_cart.add_trace(go.Scatter(x=MONTHS, y=df["Cart Abandonment"], name="Current",
        line=dict(color=DYSON_COPPER, width=2.5), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
    fig_cart.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_cart.update_layout(**LAYOUT, title=dict(text="Cart Abandonment (%) — lower is better", font=dict(color="#aaa", size=12), x=0))
    fig_cart.update_yaxes(ticksuffix="%")
    st.plotly_chart(fig_cart, use_container_width=True)

# ─────────────────────────────────────────
# NPS — PROMOTERS / PASSIVES / DETRACTORS
# ─────────────────────────────────────────
st.markdown('<div class="section-label">Net Promoter Score (NPS)</div>', unsafe_allow_html=True)

promo = min(cur["Promoters"], 80)
pass_ = min(cur["Passives"], 35)
det = max(cur["Detractors"], 5)
total = promo + pass_ + det
promo_pct = round(promo / total * 100)
pass_pct = round(pass_ / total * 100)
det_pct = 100 - promo_pct - pass_pct

col_nps, col_nps_chart = st.columns([1, 2])
with col_nps:
    st.markdown(f"""
    <div class="nps-card">
      <div class="kpi-label">Customer Sentiment · {focus_month} {selected_year}</div>
      <div class="nps-row">
        <div class="nps-segment nps-promoter" title="Promoters scored 9-10. They love Dyson and recommend it.">
          <div class="nps-emoji">😊</div>
          <div class="nps-pct nps-pct-promoter">{promo_pct}%</div>
          <div class="nps-name">Promoters</div>
        </div>
        <div class="nps-segment nps-passive" title="Passives scored 7-8. Satisfied but not enthusiastic.">
          <div class="nps-emoji">😐</div>
          <div class="nps-pct nps-pct-passive">{pass_pct}%</div>
          <div class="nps-name">Passives</div>
        </div>
        <div class="nps-segment nps-detractor" title="Detractors scored 0-6. Unhappy customers who may hurt the brand.">
          <div class="nps-emoji">😠</div>
          <div class="nps-pct nps-pct-detractor">{det_pct}%</div>
          <div class="nps-name">Detractors</div>
        </div>
      </div>
      <div class="kpi-benchmark" style="margin-top:12px;">Healthy: Promoters >60% · Detractors &lt;15%</div>
    </div>
    """, unsafe_allow_html=True)

with col_nps_chart:
    promo_trend = [min(df.iloc[i]["Promoters"] / (df.iloc[i]["Promoters"] + df.iloc[i]["Passives"] + df.iloc[i]["Detractors"]) * 100, 80) for i in range(12)]
    pass_trend  = [min(df.iloc[i]["Passives"]  / (df.iloc[i]["Promoters"] + df.iloc[i]["Passives"] + df.iloc[i]["Detractors"]) * 100, 35) for i in range(12)]
    det_trend   = [100 - promo_trend[i] - pass_trend[i] for i in range(12)]

    fig_nps = go.Figure()
    fig_nps.add_hline(y=60, line_dash="dot", line_color=GOOD_GREEN,
        annotation_text="✓ Promoter target (60%)", annotation_font_color=GOOD_GREEN, annotation_font_size=10)
    fig_nps.add_trace(go.Scatter(x=MONTHS, y=promo_trend, name="😊 Promoters",
        line=dict(color="#16a34a", width=2.5), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
    fig_nps.add_trace(go.Scatter(x=MONTHS, y=pass_trend, name="😐 Passives",
        line=dict(color="#d97706", width=2), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
    fig_nps.add_trace(go.Scatter(x=MONTHS, y=det_trend, name="😠 Detractors",
        line=dict(color="#dc2626", width=2), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
    fig_nps.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_nps.update_layout(**LAYOUT, title=dict(text="NPS Segment Trend (%)", font=dict(color="#aaa", size=12), x=0))
    fig_nps.update_yaxes(ticksuffix="%", range=[0, 95])
    st.plotly_chart(fig_nps, use_container_width=True)

# ─────────────────────────────────────────
# ROAS + STOCK OUT
# ─────────────────────────────────────────
st.markdown('<div class="section-label">Commercial Efficiency</div>', unsafe_allow_html=True)
col_r, col_s = st.columns(2)

with col_r:
    fig_roas = go.Figure()
    fig_roas.add_hline(y=3.5, line_dash="dot", line_color=GOOD_GREEN,
        annotation_text="✓ Healthy ROAS (3.5x)", annotation_font_color=GOOD_GREEN, annotation_font_size=10)
    fig_roas.add_hline(y=2.5, line_dash="dot", line_color=BAD_RED,
        annotation_text="✗ Critical (2.5x)", annotation_font_color=BAD_RED, annotation_font_size=10)
    fig_roas.add_trace(go.Scatter(x=MONTHS, y=df_comp["ROAS"], name=compare,
        line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
    fig_roas.add_trace(go.Scatter(x=MONTHS, y=df["ROAS"], name="Current",
        line=dict(color=DYSON_COPPER, width=2.5), mode="lines+markers", marker=dict(size=5, color=DYSON_COPPER)))
    fig_roas.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_roas.update_layout(**LAYOUT, title=dict(text="ROAS — Return on Ad Spend", font=dict(color="#aaa", size=12), x=0))
    fig_roas.update_yaxes(ticksuffix="x")
    st.plotly_chart(fig_roas, use_container_width=True)

with col_s:
    fig_stock = go.Figure()
    fig_stock.add_hline(y=4, line_dash="dot", line_color=WARN_AMBER,
        annotation_text="⚠ Watch (4%)", annotation_font_color=WARN_AMBER, annotation_font_size=10)
    fig_stock.add_hline(y=7, line_dash="dot", line_color=BAD_RED,
        annotation_text="✗ Critical (7%)", annotation_font_color=BAD_RED, annotation_font_size=10)
    fig_stock.add_trace(go.Scatter(x=MONTHS, y=df_comp["Stock Out Rate"], name=compare,
        line=dict(color=COMP_COLOR, width=1.5, dash="dot"), mode="lines"))
    fig_stock.add_trace(go.Scatter(x=MONTHS, y=df["Stock Out Rate"], name="Current",
        line=dict(color="#f87171", width=2.5), mode="lines+markers", marker=dict(size=5, color="#f87171")))
    fig_stock.add_vline(x=focus_month, line_width=1, line_dash="dash", line_color="#C47A3A", opacity=0.3)
    fig_stock.update_layout(**LAYOUT, title=dict(text="Stock Out Rate (%) — lower is better", font=dict(color="#aaa", size=12), x=0))
    fig_stock.update_yaxes(ticksuffix="%")
    st.plotly_chart(fig_stock, use_container_width=True)

# ─────────────────────────────────────────
# CHANNEL COMPARISON TABLE
# ─────────────────────────────────────────
st.markdown(f'<div class="section-label">Channel Comparison — {focus_month} {selected_year}</div>', unsafe_allow_html=True)

table_rows = []
for ch in list(BASE.keys()):
    d = gen_channel_data(ch).iloc[midx]
    table_rows.append({
        "Channel": ch,
        "Revenue": f"${d['Revenue']/1000:.0f}K",
        "Conv. Rate": f"{d['Conversion Rate']:.1f}%",
        "AOV": f"${d['AOV']:.0f}",
        "Bounce Rate": f"{d['Bounce Rate']:.0f}%",
        "Cart Aband.": f"{d['Cart Abandonment']:.0f}%",
        "Promoters": f"{min(d['Promoters']/(d['Promoters']+d['Passives']+d['Detractors'])*100,80):.0f}%",
        "Stock Out": f"{d['Stock Out Rate']:.1f}%",
        "ROAS": f"{d['ROAS']:.1f}x",
    })

df_table = pd.DataFrame(table_rows)
st.dataframe(df_table, use_container_width=True, hide_index=True)

# ─────────────────────────────────────────
# SELL-THROUGH RATE
# ─────────────────────────────────────────
st.markdown(f'<div class="section-label">🚨 Sell-Through Rate by Retailer — {focus_month} {selected_year}</div>', unsafe_allow_html=True)

np.random.seed(midx * 7 + 13)
sell_data = []
for ch in list(BASE.keys()):
    stock = int(np.random.uniform(200, 800))
    sold_pct = np.random.uniform(0.45, 0.95)
    sold = int(stock * sold_pct)
    remaining = stock - sold
    st_rate = round(sold_pct * 100, 1)
    flag = "🔴 Critical" if st_rate > 85 else ("🟡 Watch" if st_rate > 70 else "🟢 Healthy")
    sell_data.append({"Retailer": ch, "Stock Available": stock, "Units Sold": sold,
                      "Remaining Stock": remaining, "Sell-Through Rate": st_rate, "Status": flag})

df_sell = pd.DataFrame(sell_data).sort_values("Sell-Through Rate", ascending=False)

col_sell_chart, col_sell_table = st.columns([2, 1])
with col_sell_chart:
    colors = ["#dc2626" if r > 85 else ("#d97706" if r > 70 else DYSON_COPPER) for r in df_sell["Sell-Through Rate"]]
    fig_sell = go.Figure()
    fig_sell.add_hline(y=85, line_dash="dash", line_color="#dc2626",
        annotation_text="🔴 Critical (85%)", annotation_font_color="#dc2626", annotation_font_size=10)
    fig_sell.add_hline(y=70, line_dash="dash", line_color="#d97706",
        annotation_text="🟡 Watch (70%)", annotation_font_color="#d97706", annotation_font_size=10)
    fig_sell.add_trace(go.Bar(x=df_sell["Retailer"], y=df_sell["Sell-Through Rate"],
        marker_color=colors,
        text=[f"{v}%" for v in df_sell["Sell-Through Rate"]],
        textposition="outside", textfont=dict(size=12, color="#555")))
    fig_sell.update_layout(**LAYOUT, title=dict(text="Sell-Through Rate % by Retailer", font=dict(color="#aaa", size=12), x=0))
    fig_sell.update_yaxes(ticksuffix="%", range=[0, 110])
    st.plotly_chart(fig_sell, use_container_width=True)

with col_sell_table:
    st.dataframe(df_sell[["Retailer", "Sell-Through Rate", "Remaining Stock", "Status"]],
        use_container_width=True, hide_index=True)
    st.markdown("""
    <div class="flag-legend">
      🔴 <strong>Critical (&gt;85%)</strong> — Reorder now<br>
      🟡 <strong>Watch (70–85%)</strong> — Flag to supply chain<br>
      🟢 <strong>Healthy (&lt;70%)</strong> — No action needed
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div style="margin-top:40px; padding-top:16px; border-top:1px solid #E8E4DC; font-size:11px; color:#bbb; text-align:center;">Dyson Ecommerce Intelligence · Prototype · Maria Ostos · 2025 · All data is simulated for demonstration purposes</div>', unsafe_allow_html=True)
