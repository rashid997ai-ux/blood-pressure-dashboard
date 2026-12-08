"""Blood Pressure Analytics Dashboard | Rashid Data Works"""

import base64
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Blood Pressure Analytics | Rashid Data Works",
                   page_icon="🩺", layout="wide", initial_sidebar_state="auto")

USA, YAN = "USA (NHANES)", "Yanomami"
MAROON, TAN, INK = "#7A1024", "#E3C19A", "#231A1A"
COLORS = {USA: MAROON, YAN: TAN}
PAGES = {"Overview": ":material/home:", "Trends": ":material/trending_up:",
         "Segments": ":material/groups:", "Insights": ":material/lightbulb:"}


def uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def icon(body, width, box="0 0 24 24", color="#fff"):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="none" '
           f'stroke="{color}" stroke-width="2" stroke-linecap="round" '
           f'stroke-linejoin="round">{body}</svg>')
    return f'<img src="{uri(svg)}" width="{width}" alt="">'


DOC = '<path d="M6 3h8l4 4v14H6zM9 11h6M9 15h6"/>'
DROP = '<path d="M12 3C9 8 6 11 6 15a6 6 0 0 0 12 0c0-4-3-7-6-12z"/>'
PEOPLE = ('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2"/>'
          '<path d="M3 20c0-8 12-8 12 0M16 14c4 0 5 3 5 5"/>')
TREND = '<path d="M4 4v16h16M7 15l4-5 3 3 5-7"/>'
LOGO = '<path d="M5 21v-7M12 21V6M19 21v-11" stroke-width="3.5"/>'
HEART = (f'<path d="M12 21C-6 10 5-2 12 6c7-8 18 4 0 15z" fill="{MAROON}"/>'
         '<path d="M3 11h5l2-4 3 8 2-4h6" stroke="#fff" stroke-width="1.4"/>')
PULSE = '<path d="M0 40h45l7-12 8 34 10-58 9 36h35c-30-20-8-42 6-22 14-20 36 2 6 22h54"/>'

st.html("""<style>
.stApp {background:#FAF4EE; color:#231A1A;}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stMainBlockContainer"] {padding:2.5rem 1.5rem 1rem; max-width:1600px;}
[data-testid="stMain"] p, [data-testid="stMain"] h3 {color:#231A1A;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#4B0D1B,#35070F);}
[data-testid="stSidebar"] button {justify-content:flex-start; background:transparent;
  border:0; min-height:48px;}
[data-testid="stSidebar"] button p {color:#fff; font-size:16px; font-weight:600;}
[data-testid="stSidebar"] button span {color:#fff;}
[data-testid="stSidebar"] button[kind="primary"] {background:#8E1229;}
[class*="st-key-tab_"] button {border-radius:30px; background:#F1E5DA; border:0;}
[class*="st-key-tab_"] button[kind="primary"] {background:#8E1229;}
[class*="st-key-tab_"] button[kind="primary"] p {color:#fff;}
[class*="st-key-card"] {background:#fff; border:1px solid #EADBCF; border-radius:16px;
  padding:16px; box-shadow:0 4px 14px rgba(75,13,27,.07);}
.brand {text-align:center; color:#fff; font:700 23px Georgia,serif; line-height:1.3;}
.slogan {color:#F3DCC8; font:italic 17px Georgia,serif; line-height:1.7;
  border-top:1px solid #8a5a60; padding:22px 8px; margin-top:12px;}
.head {display:flex; align-items:center; gap:22px; flex-wrap:wrap;}
.title {font-size:34px; font-weight:800; color:#2B0D12; line-height:1.2;}
.sub {font:italic 16px Georgia,serif; color:#4d3b3b;}
.badge {margin-left:auto; border:1px solid #E2CFC0; border-radius:30px;
  padding:9px 18px; font-size:12px; font-weight:700;}
.kpi {display:flex; align-items:center; gap:16px; padding:20px; min-height:118px;
  border-radius:16px; border:1px solid #EADBCF; box-shadow:0 4px 14px rgba(75,13,27,.08);
  background:linear-gradient(165deg,#fff 60%,#F8E3DF);}
.dot {flex:0 0 56px; height:56px; border-radius:50%; background:#7A1024;
  display:flex; align-items:center; justify-content:center;}
.kpi small {font-size:12px; font-weight:800; text-transform:uppercase;}
.kpi b {display:block; font-size:32px;}
.kpi b i {font-size:13px; font-style:normal; font-weight:500;}
.h {font-size:18px; font-weight:800; color:#2B0D12;}
.ins {border-radius:16px; overflow:hidden; border:1px solid #EADBCF; background:#fff;}
.ins div {background:#7A1024; color:#fff; padding:14px 18px; font-size:18px; font-weight:800;}
.ins ul {margin:0; padding:14px 18px 14px 36px; line-height:1.6; color:#231A1A;}
.ins li {margin-bottom:8px;}
.head>img {border-right:2px solid #7A1024; padding-right:20px;}
.kpi {position:relative; overflow:hidden;}
.kpi:after {content:""; position:absolute; left:-10%; right:-10%; bottom:-38px; height:70px;
  border-radius:48% 52% 0 0; background:rgba(170,40,60,.07); transform:rotate(-3deg);}
.h {border-left:5px solid #7A1024; padding-left:10px;}
.ins li {list-style:none; position:relative;}
.ins li:before {content:"✓"; position:absolute; left:-22px; color:#D99A2B; font-weight:900;}
.stats {font-size:15px; margin:12px 0;}
.note {font:italic 13px Georgia,serif; color:#52423f; line-height:1.6;}
[data-testid="stSidebar"] button>div {width:100%; justify-content:flex-start;
  padding-left:12px; gap:12px;}
.disc {background:#F6E7DD; border-left:5px solid #7A1024; border-radius:10px;
  padding:14px 18px; color:#231A1A;}
.kpis {display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px;}
.kpis .kpi {height:122px; min-height:0; box-sizing:border-box; padding:14px;}
.kpis small {display:block; line-height:1.3;}
.kpis b {white-space:nowrap;}
@media (max-width:1100px) {
  .kpis {grid-template-columns:repeat(2,minmax(0,1fr));}
  .st-key-toolbar [data-testid="stHorizontalBlock"],
  .st-key-overview [data-testid="stHorizontalBlock"] {flex-wrap:wrap;}
  .st-key-toolbar [data-testid="stColumn"] {flex:1 1 20% !important; min-width:20% !important;}
  .st-key-toolbar [data-testid="stColumn"]:nth-child(5) {display:none;}
  .st-key-toolbar [data-testid="stColumn"]:nth-child(6),
  .st-key-overview [data-testid="stColumn"] {flex:1 1 100% !important; min-width:100% !important;}
}
@media (max-width:640px) {
  [data-testid="stMainBlockContainer"] {padding:3.5rem .75rem 1rem;}
  .head {gap:10px;} .head>img {width:44px; padding-right:10px;}
  .head>div:not(.badge) {flex:1; min-width:0;}
  .title {font-size:21px;} .sub {font-size:13px;}
  .badge {margin-left:0; font-size:11px;}
  .kpis {gap:8px;}
  .kpis .kpi {flex-direction:column; justify-content:center; text-align:center;
    gap:4px; height:140px; padding:8px;}
  .kpis .dot {flex:0 0 40px; width:40px; height:40px;}
  .kpis small {font-size:10px;} .kpis b {font-size:24px;}
  .st-key-toolbar [data-testid="stColumn"] {flex:1 1 40% !important; min-width:40% !important;}
}
</style>""")


def prepare(df, name):
    if name == USA and "bp_avg" not in df.columns:
        bp = df[["bp1", "bp2", "bp3"]].apply(pd.to_numeric, errors="coerce").mean(axis=1)
    else:
        bp = pd.to_numeric(df["bp_avg" if name == USA else "bp"], errors="coerce")
    out = pd.DataFrame({"Age": pd.to_numeric(df["age"], errors="coerce"),
                        "BP": bp, "Population": name})
    return out.dropna()


def read_csv(population):
    here = Path(__file__).resolve().parent
    for folder in (here, here / "data"):
        for name in (f"blood-pressure-{population}.csv", f"blood_pressure_{population}.csv"):
            if (folder / name).exists():
                return pd.read_csv(folder / name)
    raise FileNotFoundError(f"blood-pressure-{population}.csv not found. "
                            "Put it next to app.py or in the data folder.")


@st.cache_data
def get_data():
    return pd.concat([prepare(read_csv("usa"), USA), prepare(read_csv("yanomami"), YAN)],
                     ignore_index=True)


def corr(df):
    if df["Age"].nunique() < 2 or df["BP"].nunique() < 2:
        return np.nan
    return df["Age"].corr(df["BP"])


def fit(df):
    if df["Age"].nunique() < 2:
        return None
    slope, intercept = np.polyfit(df["Age"], df["BP"], 1)
    return slope, intercept, corr(df) ** 2


CONFIG = {"displayModeBar": False, "scrollZoom": False, "doubleClick": False,
          "showAxisDragHandles": False}


def show(fig, height, key):
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    fig.update_layout(height=height, template="plotly_white", font_color=INK,
                      paper_bgcolor="#fff", plot_bgcolor="#fff",
                      margin=dict(l=10, r=10, t=30, b=10),
                      dragmode=False,
                      legend=dict(orientation="h", x=0, y=1.02, yanchor="bottom",
                                  itemclick=False, itemdoubleclick=False))
    st.plotly_chart(fig, theme=None, key=key, config=CONFIG)


def scatter(df, height, key):
    fig = go.Figure()
    for name, g in df.groupby("Population"):
        color = MAROON if name == USA else "#B7834A"
        fig.add_scatter(x=g["Age"], y=g["BP"], mode="markers", name=name,
                        marker=dict(color=color, size=6, opacity=0.6))
        model = fit(g)
        if model:
            x = np.array([g["Age"].min(), g["Age"].max()])
            fig.add_scatter(x=x, y=model[0] * x + model[1], mode="lines",
                            line=dict(color=color, width=3), showlegend=False)
    fig.update_layout(xaxis_title="Age (years)", yaxis_title="Systolic BP (mmHg)")
    show(fig, height, key)


try:
    all_data = get_data()
except Exception as error:
    st.error(f"Data loading error: {error}")
    st.stop()

st.session_state.setdefault("page", "Overview")


def go_to(name):
    st.session_state.page = name


def nav(prefix, container, label, glyph=None):
    active = st.session_state.page == label
    container.button(label, key=f"{prefix}{label}", icon=glyph, width="stretch",
                     type="primary" if active else "secondary",
                     on_click=go_to, args=(label,))


with st.sidebar:
    st.html(f'<div class="brand">{icon(LOGO, 62, color=TAN)}<br>Rashid<br>Data Works</div>')
    for label, glyph in PAGES.items():
        nav("side_", st, label, glyph)
    st.html('<div class="slogan">Data Today...<br>Better Health<br>Tomorrow</div>'
            + icon(PULSE, "100%", "0 0 220 70", TAN))

st.html(f'<div class="head">{icon(HEART, 76, color=MAROON)}<div>'
        '<div class="title">Blood Pressure Analytics Dashboard</div>'
        '<div class="sub">Analyzing systolic blood pressure patterns across USA (NHANES) '
        'and Yanomami populations.</div></div>'
        '<div class="badge">Source: NHANES &amp; Yanomami &nbsp; ● Static Dataset</div></div>')

kpi_row = st.container()   # filled after the filters are read

*tabs, _, age_col = st.container(key="toolbar").columns([1, 1, 1, 1, .3, 1.5], vertical_alignment="bottom")
for column, label in zip(tabs, PAGES):
    nav("tab_", column, label)
AGES = {"All Ages": (0, 200), "0-18": (0, 18), "19-35": (18, 35),
        "36-50": (35, 50), "51+": (50, 200)}
age_label = age_col.selectbox("Age Range", list(AGES), label_visibility="collapsed",
                              format_func=lambda a: f"Age Range: {a}")
low, high = AGES[age_label]

data = all_data[(all_data["Age"] > low) & (all_data["Age"] <= high)
                | ((low == 0) & (all_data["Age"] == 0))]
if data.empty:
    st.warning("No records match these filters. Choose another age range.")
    st.stop()

r_all = corr(data)
cards = [
    (DOC, "Total records", f"{len(data):,}", ""),
    (DROP, "Average systolic BP", f"{data['BP'].mean():.1f}", "mmHg"),
    (PEOPLE, "Average age", f"{data['Age'].mean():.1f}", "years"),
    (TREND, "BP-age correlation", "N/A" if pd.isna(r_all) else f"{r_all:.3f}", ""),
]
kpi_row.html('<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="dot">{icon(shape, 26)}</div>'
    f'<div><small>{label}</small><b>{value} <i>{unit}</i></b></div></div>'
    for shape, label, value, unit in cards) + '</div>')

groups = {name: g for name, g in data.groupby("Population")}
insights = [f"Average systolic BP is {data['BP'].mean():.1f} mmHg."]
for name, g in groups.items():
    r = corr(g)
    if not pd.isna(r):
        trend = ("shows little linear link with age" if abs(r) < 0.2 else
                 "tends to rise with age" if r > 0 else "tends to fall with age")
        insights.append(f"{name}: BP {trend} (r = {r:.3f}).")
if len(groups) == 2:
    diff = groups[USA]["BP"].mean() - groups[YAN]["BP"].mean()
    insights.append(f"USA average is {abs(diff):.1f} mmHg "
                    f"{'higher' if diff >= 0 else 'lower'} than Yanomami.")
insights.append("USA uses three readings per person, Yanomami one.")
insight_box = ('<div class="ins"><div>Key Insights</div><ul>'
               + "".join(f"<li>{text}</li>" for text in insights) + "</ul></div>")
DISCLAIMER = ("Exploratory analysis only. It does not establish causation "
              "or validate a clinical prediction model.")

page = st.session_state.page

if page == "Overview":
    left, right = st.container(key="overview").columns([2.8, 1.2])
    with left:
        with st.container(key="card_hist"):
            st.html('<div class="h">Systolic BP Distribution</div>')
            fig = go.Figure()
            for name, g in groups.items():
                fig.add_histogram(x=g["BP"], name=name, marker_color=COLORS[name],
                                  xbins=dict(start=60, end=180, size=5))
            fig.update_layout(barmode="group", bargap=0.15, yaxis_title="Count",
                              xaxis_title="Systolic Blood Pressure (mmHg)")
            show(fig, 290, "hist")
        with st.container(key="card_reg"):
            name = USA if USA in groups else YAN
            model = fit(groups[name])
            text, chart = st.columns([1.4, 1])
            with text:
                st.html(f'<div class="h">Exploratory Linear Regression ({name})</div>'
                        + (f'<div class="stats"><b>Slope:</b> {model[0]:.4f} mmHg/year | '
                           f'<b>Intercept:</b> {model[1]:.2f} mmHg | '
                           f'<b>R²:</b> {model[2]:.4f}</div>' if model else "")
                        + f'<div class="note">{DISCLAIMER}</div>')
            with chart:
                scatter(groups[name], 200, "mini")
    with right:
        with st.container(key="card_pie"):
            st.html('<div class="h">Population Segments</div>')
            fig = go.Figure(go.Pie(
                labels=list(groups), values=[len(g) for g in groups.values()],
                hole=0.65, textinfo="percent", sort=False,
                marker_colors=[COLORS[n] for n in groups]))
            fig.add_annotation(text=f"<b>{len(data):,}</b><br>Records",
                               showarrow=False, font_size=17)
            fig.update_traces(textinfo="none")
            fig.update_layout(height=270, margin=dict(l=5, r=5, t=5, b=5),
                              paper_bgcolor="#fff", font_color=INK,
                              legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.05,
                                          itemclick=False, itemdoubleclick=False))
            fig.data[0].labels = [f"{n} {len(g) / len(data):.1%}" for n, g in groups.items()]
            st.plotly_chart(fig, theme=None, key="pie", config=CONFIG)
        st.html(insight_box)

elif page == "Trends":
    with st.container(key="card_trend"):
        st.html('<div class="h">Age vs Systolic Blood Pressure</div>')
        scatter(data, 460, "trend")
        rows = {n: fit(g) for n, g in groups.items() if fit(g)}
        if rows:
            st.dataframe(pd.DataFrame.from_dict(
                rows, orient="index",
                columns=["Slope (mmHg/year)", "Intercept (mmHg)", "R²"]).round(4))
        st.caption(DISCLAIMER)

elif page == "Segments":
    labels = ["0-18", "19-35", "36-50", "51+"]
    seg = data.assign(Group=pd.cut(data["Age"], [-1, 18, 35, 50, 200],
                                   labels=labels).astype(str))
    with st.container(key="card_seg"):
        st.html('<div class="h">Systolic BP by Age Group</div>')
        fig = go.Figure()
        for name, g in seg.groupby("Population"):
            fig.add_box(x=g["Group"], y=g["BP"], name=name, marker_color=COLORS[name])
        fig.update_xaxes(categoryorder="array", categoryarray=labels)
        fig.update_layout(boxmode="group", yaxis_title="Systolic BP (mmHg)")
        show(fig, 430, "box")
        table = seg.groupby(["Population", "Group"]).agg(
            Records=("BP", "count"), Average_BP=("BP", "mean"))
        st.dataframe(table.round(2).reset_index(), hide_index=True)

else:
    st.html(insight_box)
    summary = data.groupby("Population").agg(
        Records=("BP", "count"), Average_Age=("Age", "mean"),
        Average_BP=("BP", "mean"), Min_BP=("BP", "min"), Max_BP=("BP", "max"))
    with st.container(key="card_sum"):
        st.dataframe(summary.round(2).reset_index().rename(columns=lambda c: c.replace("_", " ")),
                     hide_index=True)
    st.html(f'<div class="disc">{DISCLAIMER} Educational use only, not medical advice.</div>')
