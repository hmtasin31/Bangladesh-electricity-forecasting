import datetime as dt

import joblib
import pandas as pd
import streamlit as st
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split

st.set_page_config(page_title="Dhaka Load Shedding", page_icon="⚡", layout="wide")



# ---------- model (straight from the pickle file) ----------
@st.cache_resource
def load():
    b = joblib.load("model_bundle.pkl")
    df = b["df"].copy()
    df["Date"] = pd.to_datetime(df["Date"])
    return b["model"], df, b["X"].copy(), b["unit"], b["load_std"], b["load_mean"]


model, df, X, unit, load_std, load_mean = load()
NAME = {"RandomForestRegressor": "Random Forest",
        "GradientBoostingRegressor": "Gradient Boosting"}.get(type(model).__name__, type(model).__name__)


def predict(day):
    """Return (predicted load shedding in MW, recorded MW or None)."""
    d = pd.Timestamp(day)
    rows = df[df["Date"] == d]
    actual = None
    if not rows.empty:
        actual = max(0.0, float(rows["Dhaka_load"].iloc[0] * load_std + load_mean))
    else:
        # No data: take the days within 3 days of this calendar date in every year,
        # run the model on each one's demand and supply, then average the predictions
        gap = (df["Date"].dt.dayofyear - d.dayofyear).abs()
        rows = df[(gap <= 3) | (gap >= 362)]
    x = X.loc[rows.index].copy()
    x["Date"] = int(round(X["Date"].min() + (d - df["Date"].min()).days * unit))
    mw = model.predict(x) * load_std + load_mean
    return max(0.0, float(mw.mean())), actual


@st.cache_data
def year_2026():
    days = pd.date_range("2026-01-01", "2026-12-31")
    return pd.DataFrame({"Date": days,
                         "Load shedding (MW)": [round(predict(d)[0], 1) for d in days]})


# ---------- design ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&display=swap');
#MainMenu, footer, header {visibility:hidden;}
.stApp {background-color:#14171c; color:#e5e9f0;
  background-image:linear-gradient(rgba(148,163,184,.08) 1px,transparent 1px),
  linear-gradient(90deg,rgba(148,163,184,.08) 1px,transparent 1px);
  background-size:56px 56px;}
.stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp label {font-family:'Space Grotesk',sans-serif;}
.block-container {max-width:1180px; padding-top:1.5rem;}
.nav {display:flex; align-items:center; gap:12px; font-size:1.3rem; font-weight:700;
  padding-bottom:14px; border-bottom:1px solid #2b323d;}
.nav i {font-style:normal; background:#2563eb; border-radius:10px; padding:4px 11px;}
.nav b {color:#74a7ff;}
.wire {height:2px; margin-bottom:34px;
  background:linear-gradient(90deg,transparent,#2563eb,#fbbf24,transparent) 0 0/50% 100%;
  animation:flow 3s linear infinite;}
@keyframes flow {to {background-position:200% 0;}}
.hero {text-align:center; margin-bottom:28px;}
.hero h1 {font-size:clamp(2rem,4.5vw,3.4rem); margin:0; color:#fff;}
.hero p {color:#aeb8c7; font-size:1.1rem;}
div[data-testid="stVerticalBlockBorderWrapper"] {background:#191e26; border-radius:16px;}
a[data-testid="stPageLink-NavLink"] {border:1px solid #2b323d; justify-content:center;}
.stFormSubmitButton button, .stDownloadButton button {width:100%; background:#2563eb; color:#fff;
  border:0; border-radius:10px; padding:.7rem; font-weight:700;}
.stFormSubmitButton button:hover, .stDownloadButton button:hover {background:#1d4ed8; color:#fff;}
.result {text-align:center; padding:12px 0;}
.result svg {width:110px;}
.result .mw {font-size:3.4rem; font-weight:700; color:#fbbf24;}
.result div {color:#aeb8c7;}
.stats {display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:8px 0 14px;}
.stats div {border:1px solid #2b323d; border-radius:12px; padding:12px; color:#aeb8c7;}
.stats b {display:block; font-size:1.7rem; color:#74a7ff;}
@media (prefers-reduced-motion:reduce) {.wire {animation:none;}}
</style>
<div class="nav"><i>⚡</i><span>Dhaka<b>Grid</b></span></div>
<div class="wire"></div>
<div class="hero"><h1>Dhaka load shedding prediction</h1>
<p>Pick a date and see how much load shedding the model expects.</p></div>
""", unsafe_allow_html=True)


def bulb(mw):
    # More load shedding = dimmer bulb
    glow = max(0.1, 1 - mw / 500)
    return (f'<svg viewBox="0 0 100 130" style="filter:drop-shadow(0 0 {glow*28:.0f}px #fbbf24)">'
            f'<path d="M50 6C27 6 12 23 12 44c0 19 17 28 20 48h36c3-20 20-29 20-48C88 23 73 6 50 6z" '
            f'fill="#fbbf24" fill-opacity="{glow:.2f}" stroke="#fde68a" stroke-width="2"/>'
            '<path d="M34 99h32M36 108h28M40 117h20" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/></svg>')


FIRST, LAST = dt.date(2019, 11, 21), dt.date(2030, 12, 31)


def home():
  with st.container(border=True):
    st.subheader("Predict by date")
    st.session_state.setdefault("date", min(max(dt.date.today(), FIRST), LAST))
    st.session_state.setdefault("picked", st.session_state.date)
    with st.form("predict", border=False):
        st.date_input("Type or select a date (DD/MM/YYYY)", key="picked",
                      format="DD/MM/YYYY", min_value=FIRST, max_value=LAST)
        st.form_submit_button("⚡ Predict load shedding")
    day = st.session_state.date = st.session_state.picked

    mw, actual = predict(day)
    level = ("Little or none" if mw < 20 else "Low" if mw < 100
             else "Medium" if mw < 300 else "High")
    note = (f"Recorded in the dataset: {actual:.1f} MW" if actual is not None
            else "Estimate from the same time of year in past data")
    st.markdown(f'<div class="result">{bulb(mw)}<div class="mw">{mw:.1f} MW</div>'
                f'<h3>{level}</h3><div>{note}</div></div>', unsafe_allow_html=True)

  st.subheader("Full year 2026")
  year = year_2026()
  st.line_chart(year, x="Date", y="Load shedding (MW)", color="#fbbf24")
  st.download_button("Download 2026 predictions (CSV)", year.to_csv(index=False),
                     "dhaka_load_shedding_2026.csv", "text/csv")
  st.caption(f"Data ends on {df['Date'].max():%d/%m/%Y}. Days without data are estimates, "
             "not measured outages.")


def about():
    Xtr, Xte, ytr, yte = train_test_split(X, df["Dhaka_load"], test_size=0.20, random_state=42)
    actual, pred = yte * load_std + load_mean, model.predict(Xte) * load_std + load_mean
    items = [("Train R²", f"{model.score(Xtr, ytr):.4f}"),
             ("Test R²", f"{model.score(Xte, yte):.4f}"),
             ("MSE (MW²)", f"{mean_squared_error(actual, pred):.1f}"),
             ("MAE (MW)", f"{mean_absolute_error(actual, pred):.2f}"),
             ("n_estimators", model.n_estimators)]
    st.subheader("About the model")
    st.write(f"This project uses a {NAME} Regressor. Its inputs are the date, Dhaka's "
             "demand, supply and the gap between them.")
    st.markdown('<div class="stats">' + "".join(f"<div>{k}<b>{v}</b></div>" for k, v in items)
                + "</div>", unsafe_allow_html=True)


pages = [st.Page(home, title="Prediction", default=True),
         st.Page(about, title="About the model", url_path="about")]
current = st.navigation(pages, position="hidden")
for col, page in zip(st.columns([1, 1, 3]), pages):
    col.page_link(page)
current.run()