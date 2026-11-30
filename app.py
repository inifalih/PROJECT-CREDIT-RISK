import hashlib
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==========================================
# 1. KONFIGURASI HALAMAN & TEMA TERANG
# ==========================================
st.set_page_config(
    page_title="Credit Risk & Data Platform Monitor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #F8FAFC;
            color: #0F172A;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
            max-width: 1360px;
        }
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }
        section[data-testid="stSidebar"] .block-container {
            padding-top: 1.25rem;
        }
        .hero-header {
            background: linear-gradient(135deg, #FFFFFF 0%, #F1F5F9 100%);
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 20px 24px;
            margin-bottom: 18px;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        }
        .hero-title {
            font-size: 1.55rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0 0 6px 0;
            letter-spacing: -0.015em;
        }
        .hero-subtitle {
            font-size: 0.94rem;
            color: #475569;
            margin: 0 0 12px 0;
            line-height: 1.5;
        }
        .meta-pill {
            display: inline-block;
            background-color: #FFFFFF;
            color: #334155;
            border: 1px solid #CBD5E1;
            padding: 4px 11px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 8px;
            margin-top: 2px;
        }
        .kpi-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-top: 4px solid #2563EB;
            border-radius: 12px;
            padding: 15px 16px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
            height: 100%;
        }
        .kpi-card.warn {
            border-top-color: #DC2626;
        }
        .kpi-card.amber {
            border-top-color: #D97706;
        }
        .kpi-card.teal {
            border-top-color: #0284C7;
        }
        .kpi-label {
            font-size: 0.78rem;
            font-weight: 600;
            color: #64748B;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 6px;
        }
        .kpi-value {
            font-size: 1.55rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.2;
            margin-bottom: 4px;
        }
        .kpi-sub {
            font-size: 0.8rem;
            color: #475569;
            line-height: 1.35;
        }
        .section-heading {
            font-size: 1.08rem;
            font-weight: 700;
            color: #0F172A;
            margin: 8px 0 12px 0;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .summary-box {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #2563EB;
            border-radius: 12px;
            padding: 18px 20px;
            margin-bottom: 12px;
            line-height: 1.65;
            font-size: 0.92rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .summary-box-warn {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 4px solid #DC2626;
            border-radius: 12px;
            padding: 18px 20px;
            margin-bottom: 12px;
            line-height: 1.65;
            font-size: 0.92rem;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .summary-list {
            margin: 8px 0 0 0;
            padding-left: 18px;
        }
        .summary-list li {
            margin-bottom: 6px;
        }
        .action-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 15px 18px;
            margin-bottom: 12px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .action-high {
            border-left: 5px solid #DC2626;
            background-color: #FFFBFB;
        }
        .action-med {
            border-left: 5px solid #D97706;
            background-color: #FFFDF7;
        }
        .action-ok {
            border-left: 5px solid #16A34A;
            background-color: #F9FEFB;
        }
        .prio-badge {
            display: inline-block;
            padding: 2px 9px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            margin-right: 8px;
            vertical-align: middle;
        }
        .prio-high {
            background-color: #FEE2E2;
            color: #991B1B;
            border: 1px solid #FCA5A5;
        }
        .prio-med {
            background-color: #FEF3C7;
            color: #92400E;
            border: 1px solid #FCD34D;
        }
        .prio-ok {
            background-color: #DCFCE7;
            color: #166534;
            border: 1px solid #86EFAC;
        }
        .action-title {
            font-size: 0.96rem;
            font-weight: 700;
            color: #0F172A;
            vertical-align: middle;
        }
        .action-detail {
            font-size: 0.88rem;
            color: #334155;
            margin-top: 7px;
            line-height: 1.5;
        }
        .chart-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 10px 12px 14px 12px;
            margin-bottom: 16px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .chart-note {
            font-size: 0.82rem;
            color: #64748B;
            padding: 2px 8px 0 8px;
            line-height: 1.45;
        }
        .badge-info {
            display: inline-block;
            background-color: #EFF6FF;
            color: #1D4ED8;
            border: 1px solid #BFDBFE;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 600;
            margin-bottom: 10px;
        }
        div[data-testid="stExpander"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            margin-bottom: 14px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        button[data-baseweb="tab"] {
            font-weight: 600;
            font-size: 0.92rem;
            padding: 10px 18px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

GRADE_ORDER = ["A", "B", "C", "D", "E", "F", "G"]
RATIO_ORDER = ["<10%", "10-20%", "20-30%", "30-40%", ">40%"]

HOME_MAP = {
    "RENT": "Sewa",
    "MORTGAGE": "KPR",
    "OWN": "Milik sendiri",
    "OTHER": "Lainnya",
}

INTENT_MAP = {
    "DEBTCONSOLIDATION": "Konsolidasi utang",
    "MEDICAL": "Medis",
    "HOMEIMPROVEMENT": "Renovasi rumah",
    "PERSONAL": "Pribadi",
    "EDUCATION": "Pendidikan",
    "VENTURE": "Modal usaha",
}

PLOT_BG = "#FFFFFF"
PAPER_BG = "#FFFFFF"
TEXT_COLOR = "#0F172A"
GRID_COLOR = "#E2E8F0"


# ==========================================
# 2. DATA PLATFORM PIPELINE (INGESTION, DQ & GOVERNANCE)
# ==========================================
def anonymize_row_id(idx: int, salt: str = "adira_dp_2026") -> str:
    digest = hashlib.sha256(f"{salt}_{idx}".encode("utf-8")).hexdigest()[:12]
    return f"APP-{digest.upper()}"


@st.cache_data(show_spinner="Menjalankan pipeline validasi & kualitas data...")
def run_data_platform_pipeline(file_source):
    raw_df = pd.read_csv(file_source)
    raw_count = len(raw_df)

    df = raw_df.copy()
    df["source_row_idx"] = df.index
    df["record_token"] = [anonymize_row_id(i) for i in df.index]

    feature_cols = list(raw_df.columns)
    is_duplicate = df.duplicated(subset=feature_cols, keep="first")

    rule_age_invalid = (df["person_age"] < 17) | (df["person_age"] > 100)
    rule_emp_negative = df["person_emp_length"].notna() & (df["person_emp_length"] < 0)
    rule_emp_exceeds_age = df["person_emp_length"].notna() & (
        (df["person_emp_length"] > 60) | (df["person_emp_length"] > (df["person_age"] - 14))
    )
    rule_income_invalid = df["person_income"] <= 0
    rule_rate_invalid = df["loan_int_rate"].notna() & (
        (df["loan_int_rate"] < 0) | (df["loan_int_rate"] > 100)
    )

    reasons_list = []
    for i in range(len(df)):
        reasons = []
        if is_duplicate.iloc[i]:
            reasons.append("Duplikat baris")
        if rule_age_invalid.iloc[i]:
            reasons.append("Usia di luar rentang wajar (17-100)")
        if rule_emp_negative.iloc[i]:
            reasons.append("Lama kerja negatif")
        if rule_emp_exceeds_age.iloc[i]:
            reasons.append("Lama kerja tidak wajar vs usia")
        if rule_income_invalid.iloc[i]:
            reasons.append("Pendapatan <= 0")
        if rule_rate_invalid.iloc[i]:
            reasons.append("Suku bunga di luar rentang (0-100%)")
        reasons_list.append("; ".join(reasons))

    df["dq_issue"] = reasons_list
    quarantine_df = df[df["dq_issue"] != ""].copy()
    clean_df = df[df["dq_issue"] == ""].copy().reset_index(drop=True)

    clean_df["emp_length_imputed_flag"] = clean_df["person_emp_length"].isna()
    clean_df["int_rate_imputed_flag"] = clean_df["loan_int_rate"].isna()

    emp_median_by_grade = clean_df.groupby("loan_grade")["person_emp_length"].transform("median")
    clean_df["person_emp_length_clean"] = (
        clean_df["person_emp_length"]
        .fillna(emp_median_by_grade)
        .fillna(clean_df["person_emp_length"].median())
    )

    rate_median_by_grade = clean_df.groupby("loan_grade")["loan_int_rate"].transform("median")
    clean_df["loan_int_rate_clean"] = (
        clean_df["loan_int_rate"]
        .fillna(rate_median_by_grade)
        .fillna(clean_df["loan_int_rate"].median())
    )

    clean_df["status_label"] = np.where(clean_df["loan_status"] == 1, "Gagal bayar", "Lancar")
    clean_df["home_label"] = clean_df["person_home_ownership"].map(HOME_MAP).fillna(clean_df["person_home_ownership"])
    clean_df["intent_label"] = clean_df["loan_intent"].map(INTENT_MAP).fillna(clean_df["loan_intent"])

    clean_df["cicilan_pct_label"] = pd.cut(
        clean_df["loan_percent_income"],
        bins=[-np.inf, 0.10, 0.20, 0.30, 0.40, np.inf],
        labels=RATIO_ORDER,
    )

    clean_df["income_segment"] = pd.qcut(
        clean_df["person_income"],
        q=4,
        labels=["Q1 (Terendah)", "Q2 (Menengah Bawah)", "Q3 (Menengah Atas)", "Q4 (Tertinggi)"],
        duplicates="drop",
    )

    completeness_df = pd.DataFrame(
        {
            "Kolom": raw_df.columns,
            "Tipe Data": [str(raw_df[c].dtype) for c in raw_df.columns],
            "Baris Terisi": [int(raw_df[c].notna().sum()) for c in raw_df.columns],
            "Baris Kosong (Null)": [int(raw_df[c].isna().sum()) for c in raw_df.columns],
            "Kelengkapan (%)": [round(float(raw_df[c].notna().mean() * 100), 2) for c in raw_df.columns],
        }
    )

    dq_summary = {
        "raw_rows": raw_count,
        "quarantined_rows": len(quarantine_df),
        "clean_rows": len(clean_df),
        "duplicate_rows": int(is_duplicate.sum()),
        "age_anomalies": int(rule_age_invalid.sum()),
        "emp_anomalies": int((rule_emp_negative | rule_emp_exceeds_age).sum()),
        "null_emp_raw": int(raw_df["person_emp_length"].isna().sum()),
        "null_rate_raw": int(raw_df["loan_int_rate"].isna().sum()),
        "overall_default_rate": float(clean_df["loan_status"].mean() * 100),
    }

    return raw_df, clean_df, quarantine_df, completeness_df, dq_summary


def build_dynamic_insight_summary(df: pd.DataFrame, dq: dict) -> dict:
    avg_rate = df["loan_status"].mean() * 100

    grade_rates = (
        df.groupby("loan_grade", observed=False)["loan_status"]
        .mean()
        .mul(100)
        .reindex(GRADE_ORDER)
        .dropna()
    )
    high_risk_grades = [g for g, r in grade_rates.items() if r >= avg_rate]
    grade_range_txt = (
        f"Grade {high_risk_grades[0]}–{high_risk_grades[-1]} ({grade_rates.loc[high_risk_grades[0]]:.1f}% hingga {grade_rates.loc[high_risk_grades[-1]]:.1f}%)"
        if high_risk_grades
        else "Tidak ada grade di atas rata-rata"
    )

    ratio_rates = (
        df.groupby("cicilan_pct_label", observed=False)["loan_status"]
        .mean()
        .mul(100)
        .reindex(RATIO_ORDER)
        .dropna()
    )
    high_ratio_txt = (
        f"{ratio_rates.loc['30-40%']:.1f}% (30–40%) dan {ratio_rates.loc['>40%']:.1f}% (>40%)"
        if ("30-40%" in ratio_rates.index and ">40%" in ratio_rates.index)
        else f"puncak {ratio_rates.max():.1f}%"
    )

    home_rates = df.groupby("home_label")["loan_status"].mean().mul(100).sort_values(ascending=False)
    top_home = f"{home_rates.index[0]} ({home_rates.iloc[0]:.1f}%)" if len(home_rates) > 0 else "-"
    low_home = f"{home_rates.index[-1]} ({home_rates.iloc[-1]:.1f}%)" if len(home_rates) > 0 else "-"

    intent_rates = df.groupby("intent_label")["loan_status"].mean().mul(100).sort_values(ascending=False)
    top_intent = f"{intent_rates.index[0]} ({intent_rates.iloc[0]:.1f}%)" if len(intent_rates) > 0 else "-"

    med_lancar = df.loc[df["loan_status"] == 0, "loan_int_rate_clean"].median()
    med_gagal = df.loc[df["loan_status"] == 1, "loan_int_rate_clean"].median()

    return {
        "avg_rate": avg_rate,
        "grade_range_txt": grade_range_txt,
        "high_ratio_txt": high_ratio_txt,
        "top_home": top_home,
        "low_home": low_home,
        "top_intent": top_intent,
        "med_lancar": med_lancar,
        "med_gagal": med_gagal,
        "dq": dq,
    }


def build_action_items(
    df: pd.DataFrame,
    dq: dict,
    null_rate_threshold_pct: float = 5.0,
    high_risk_threshold_pct: float = 40.0,
) -> list[dict]:
    actions = []

    if dq["quarantined_rows"] > 0:
        actions.append(
            {
                "priority": "Tinggi",
                "badge_class": "prio-high",
                "card_class": "action-high",
                "area": "Data Quality & Ingestion",
                "title": f"Tinjau {dq['quarantined_rows']:,} baris di tabel karantina (`quarantine_credit_errors`)",
                "trigger": f"Terdeteksi {dq['duplicate_rows']:,} duplikat, {dq['age_anomalies']:,} anomali usia, dan {dq['emp_anomalies']:,} anomali lama kerja.",
                "action": "Periksa validasi form/ETL sumber agar nilai di luar batas wajar dan duplikasi dicegah sejak tahap ingestion.",
            }
        )

    raw_total = max(dq["raw_rows"], 1)
    rate_null_pct = (dq["null_rate_raw"] / raw_total) * 100
    emp_null_pct = (dq["null_emp_raw"] / raw_total) * 100

    if rate_null_pct >= null_rate_threshold_pct or emp_null_pct >= null_rate_threshold_pct:
        actions.append(
            {
                "priority": "Menengah",
                "badge_class": "prio-med",
                "card_class": "action-med",
                "area": "Completeness & Imputation",
                "title": f"Audit kelengkapan kolom suku bunga ({rate_null_pct:.2f}% null) & lama kerja ({emp_null_pct:.2f}% null)",
                "trigger": f"Terdapat {dq['null_rate_raw']:,} nilai kosong pada `loan_int_rate` dan {dq['null_emp_raw']:,} pada `person_emp_length`.",
                "action": "Pastikan mapping field dari sistem asal tidak terlewat dan evaluasi apakah imputasi median per grade sudah tepat untuk kebutuhan model/pelaporan.",
            }
        )

    high_ratio_df = df[df["cicilan_pct_label"].isin(["30-40%", ">40%"])]
    if len(high_ratio_df) > 0:
        hr_rate = high_ratio_df["loan_status"].mean() * 100
        if hr_rate >= high_risk_threshold_pct:
            actions.append(
                {
                    "priority": "Tinggi",
                    "badge_class": "prio-high",
                    "card_class": "action-high",
                    "area": "Credit Risk & Policy Review",
                    "title": f"Pantau segmen cicilan >=30% pendapatan (gagal bayar {hr_rate:.1f}% pada {len(high_ratio_df):,} kasus)",
                    "trigger": f"Rasio gagal bayar pada kelompok cicilan 30–40% dan >40% melampaui ambang batas {high_risk_threshold_pct:.0f}%.",
                    "action": "Soroti segmen ini pada laporan risiko kredit dan tinjau aturan batas rasio cicilan/pendapatan bersama tim terkait.",
                }
            )

    grade_rates = (
        df.groupby("loan_grade", observed=False)["loan_status"]
        .agg(n="count", rate=lambda s: s.mean() * 100)
        .reindex(GRADE_ORDER)
        .dropna(subset=["rate"])
    )
    elevated_grades = grade_rates[(grade_rates["n"] >= 20) & (grade_rates["rate"] >= high_risk_threshold_pct)]
    if not elevated_grades.empty:
        g_list = ", ".join([f"{idx} ({row['rate']:.1f}%)" for idx, row in elevated_grades.iterrows()])
        actions.append(
            {
                "priority": "Menengah",
                "badge_class": "prio-med",
                "card_class": "action-med",
                "area": "Portfolio Monitoring",
                "title": f"Evaluasi grade dengan tingkat gagal bayar tinggi: {g_list}",
                "trigger": f"Grade dengan minimal 20 data mencatat tingkat gagal bayar >= {high_risk_threshold_pct:.0f}%.",
                "action": "Pantau tren perubahan distribusi grade (data drift) dan pastikan pelabelan grade konsisten antar periode pengiriman data.",
            }
        )

    if not actions:
        actions.append(
            {
                "priority": "Normal",
                "badge_class": "prio-ok",
                "card_class": "action-ok",
                "area": "Platform & Risk Status",
                "title": "Tidak ada tindakan kritis yang terpicu pada kondisi filter saat ini",
                "trigger": "Seluruh metrik kualitas data dan risiko kredit berada dalam ambang batas acuan.",
                "action": "Lanjutkan pemantauan berkala pada jadwal ingestion dan tinjau kembali saat data baru masuk.",
            }
        )

    return actions


# ==========================================
# 3. LOAD DATA & SIDEBAR FILTER
# ==========================================
uploaded_file = st.sidebar.file_uploader("Unggah file CSV (opsional)", type=["csv"])
data_source = uploaded_file if uploaded_file is not None else "credit_risk_dataset.csv"
source_label = uploaded_file.name if uploaded_file is not None else "credit_risk_dataset.csv"

try:
    raw_df, clean_df, quarantine_df, completeness_df, dq_summary = run_data_platform_pipeline(data_source)
except FileNotFoundError:
    st.error(
        "File `credit_risk_dataset.csv` tidak ditemukan di direktori kerja. "
        "Letakkan file di folder yang sama dengan `app.py` atau unggah melalui panel kiri."
    )
    st.stop()

st.sidebar.markdown("---")
st.sidebar.subheader("🎛️ Filter Analisis Kredit")

selected_grades = st.sidebar.multiselect("Grade Pinjaman", options=GRADE_ORDER, default=GRADE_ORDER)
selected_homes = st.sidebar.multiselect(
    "Status Kepemilikan Rumah", options=list(HOME_MAP.values()), default=list(HOME_MAP.values())
)
selected_intents = st.sidebar.multiselect(
    "Tujuan Pinjaman", options=list(INTENT_MAP.values()), default=list(INTENT_MAP.values())
)

min_amt, max_amt = int(clean_df["loan_amnt"].min()), int(clean_df["loan_amnt"].max())
loan_range = st.sidebar.slider(
    "Rentang Nilai Pinjaman", min_value=min_amt, max_value=max_amt, value=(min_amt, max_amt), step=500
)

mask_pii_view = st.sidebar.checkbox("Terapkan penyamaran kolom sensitif (PII / Eksposur Pendapatan)", value=True)

st.sidebar.markdown("---")
st.sidebar.subheader("🚨 Ambang Batas Perlu Tindakan")
high_risk_threshold = st.sidebar.slider(
    "Batas gagal bayar segmen (%)",
    min_value=20.0,
    max_value=80.0,
    value=40.0,
    step=5.0,
)

filtered_df = clean_df[
    clean_df["loan_grade"].isin(selected_grades)
    & clean_df["home_label"].isin(selected_homes)
    & clean_df["intent_label"].isin(selected_intents)
    & (clean_df["loan_amnt"] >= loan_range[0])
    & (clean_df["loan_amnt"] <= loan_range[1])
].copy()

if filtered_df.empty:
    st.warning("Tidak ada data yang cocok dengan kombinasi filter saat ini. Silakan longgarkan filter di sidebar.")
    st.stop()

summary = build_dynamic_insight_summary(filtered_df, dq_summary)
action_items = build_action_items(filtered_df, dq_summary, high_risk_threshold_pct=high_risk_threshold)
active_action_count = len([a for a in action_items if a["priority"] != "Normal"])

# ==========================================
# 4. HEADER, KPI, PERLU TINDAKAN & RINGKASAN
# ==========================================
st.markdown(
    f"""
    <div class="hero-header">
        <div class="hero-title">🛡️ Dashboard Risiko Kredit & Observabilitas Data Platform</div>
        <div class="hero-subtitle">
            Pemantauan kualitas data, tata kelola/masking metadata, analisis faktor gagal bayar pembiayaan,
            serta rekomendasi tindak lanjut terprioritas.
        </div>
        <div>
            <span class="meta-pill">Sumber: {source_label}</span>
            <span class="meta-pill">Pipeline: Raw → DQ Gate → Curated Mart</span>
            <span class="meta-pill">Governance: {"PII Masking Aktif" if mask_pii_view else "Mode Detail"}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

dq_pct = (dq_summary["quarantined_rows"] / max(dq_summary["raw_rows"], 1)) * 100
k1, k2, k3, k4, k5 = st.columns(5)

with k1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Data Mentah (Raw)</div>
            <div class="kpi-value">{dq_summary['raw_rows']:,}</div>
            <div class="kpi-sub">{len(raw_df.columns)} kolom sumber ingestion</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f"""
        <div class="kpi-card warn">
            <div class="kpi-label">Dikarantina (DQ Gate)</div>
            <div class="kpi-value">{dq_summary['quarantined_rows']:,}</div>
            <div class="kpi-sub">-{dq_pct:.2f}% anomali & duplikat</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f"""
        <div class="kpi-card teal">
            <div class="kpi-label">Data Tervalidasi</div>
            <div class="kpi-value">{len(filtered_df):,}</div>
            <div class="kpi-sub">Dari {dq_summary['clean_rows']:,} baris bersih</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f"""
        <div class="kpi-card amber">
            <div class="kpi-label">Tingkat Gagal Bayar</div>
            <div class="kpi-value">{summary['avg_rate']:.2f}%</div>
            <div class="kpi-sub">Bunga: {summary['med_gagal']:.1f}% vs {summary['med_lancar']:.1f}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k5:
    alert_cls = "warn" if active_action_count > 0 else ""
    st.markdown(
        f"""
        <div class="kpi-card {alert_cls}">
            <div class="kpi-label">Perlu Tindakan Aktif</div>
            <div class="kpi-value">{active_action_count}</div>
            <div class="kpi-sub">Ambang batas risiko: {high_risk_threshold:.0f}%</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

with st.expander("🚨 Perlu Tindakan (Actionable Alerts)", expanded=True):
    for idx, item in enumerate(action_items, start=1):
        st.markdown(
            f"""
            <div class="action-card {item['card_class']}">
                <div>
                    <span class="prio-badge {item['badge_class']}">#{idx} • {item['priority'].upper()}</span>
                    <span class="action-title">{item['title']}</span>
                    <span class="meta-pill" style="float:right;">{item['area']}</span>
                </div>
                <div class="action-detail">
                    <strong>Pemicu:</strong> {item['trigger']}<br>
                    <strong>Rekomendasi tindakan:</strong> {item['action']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

with st.expander("📌 Ringkasan Data Quality & Hasil Analisis", expanded=True):
    r_col1, r_col2 = st.columns(2)
    with r_col1:
        st.markdown(
            f"""
            <div class="summary-box-warn">
                <strong>1. Ringkasan Data Quality & Governance</strong>
                <ul class="summary-list">
                    <li><b>Total baris mentah:</b> {dq_summary['raw_rows']:,} baris ({len(raw_df.columns)} kolom).</li>
                    <li><b>Baris dikarantina:</b> {dq_summary['quarantined_rows']:,} baris ({dq_summary['duplicate_rows']:,} duplikat eksak, {dq_summary['age_anomalies']:,} anomali usia, {dq_summary['emp_anomalies']:,} anomali lama kerja vs usia).</li>
                    <li><b>Kelengkapan nilai mentah:</b> <code>loan_int_rate</code> kosong {dq_summary['null_rate_raw']:,} baris dan <code>person_emp_length</code> kosong {dq_summary['null_emp_raw']:,} baris; diimputasi median per grade dengan flag transparansi.</li>
                    <li><b>Keamanan data:</b> Identitas baris ditokenisasi (<code>APP-...</code>) dan pendapatan eksak dapat disamarkan ke kuartil.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r_col2:
        st.markdown(
            f"""
            <div class="summary-box">
                <strong>2. Ringkasan Hasil Analisis Risiko Kredit</strong>
                <ul class="summary-list">
                    <li><b>Tingkat gagal bayar rata-rata:</b> {summary['avg_rate']:.2f}% pada sampel terfilter ({len(filtered_df):,} baris).</li>
                    <li><b>Grade berisiko tinggi:</b> Lonjakan tajam terjadi pada {summary['grade_range_txt']}.</li>
                    <li><b>Titik kritis rasio cicilan:</b> Risiko meningkat drastis saat rasio cicilan terhadap pendapatan melewati 30% ({summary['high_ratio_txt']}).</li>
                    <li><b>Kepemilikan rumah & tujuan pinjaman:</b> Tertinggi pada <b>{summary['top_home']}</b> dibanding <b>{summary['low_home']}</b>, dengan tujuan paling berisiko <b>{summary['top_intent']}</b>; median bunga gagal bayar <b>{summary['med_gagal']:.2f}%</b> vs lancar <b>{summary['med_lancar']:.2f}%</b>.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)


# ==========================================
# 5. NAVIGASI TAB
# ==========================================
tab_risk, tab_dq, tab_data = st.tabs(
    [
        "📊 Analisis Risiko Kredit",
        "🧪 Data Quality & Platform Health",
        "🗂️ Sampel Data & Governance",
    ]
)


# ------------------------------------------
# TAB 1: ANALISIS RISIKO KREDIT
# ------------------------------------------
with tab_risk:
    avg_default_pct = summary["avg_rate"]
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        grade_agg = (
            filtered_df.groupby("loan_grade", observed=False)
            .agg(n=("loan_status", "count"), default_rate=("loan_status", lambda s: s.mean() * 100))
            .reindex(GRADE_ORDER)
            .dropna(subset=["n"])
            .reset_index()
        )
        grade_agg["n_int"] = grade_agg["n"].astype(int)
        grade_agg["is_high_risk"] = grade_agg["default_rate"] >= avg_default_pct

        fig_grade = px.bar(
            grade_agg,
            x="loan_grade",
            y="default_rate",
            color="is_high_risk",
            color_discrete_map={False: "#3B82F6", True: "#DC2626"},
            text=grade_agg.apply(lambda r: f"{r['default_rate']:.1f}%<br>(n={r['n_int']:,})", axis=1),
            labels={
                "loan_grade": "Grade Pinjaman (A = terbaik)",
                "default_rate": "Persentase Gagal Bayar (%)",
                "is_high_risk": "Di atas rata-rata",
            },
            title="Risiko Gagal Bayar per Grade Pinjaman",
        )
        fig_grade.add_hline(
            y=avg_default_pct,
            line_dash="dash",
            line_color="#475569",
            annotation_text=f"Rata-rata: {avg_default_pct:.1f}%",
            annotation_position="top left",
        )
        fig_grade.update_traces(textposition="outside", cliponaxis=False)
        fig_grade.update_layout(
            showlegend=False,
            plot_bgcolor=PLOT_BG,
            paper_bgcolor=PAPER_BG,
            font=dict(color=TEXT_COLOR),
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor=GRID_COLOR, rangemode="tozero"),
            margin=dict(t=55, b=40, l=40, r=20),
        )
        st.plotly_chart(fig_grade, use_container_width=True)
        st.markdown(
            '<div class="chart-note">Batang merah menunjukkan grade dengan tingkat gagal bayar di atas rata-rata sampel aktif.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        ratio_agg = (
            filtered_df.groupby("cicilan_pct_label", observed=False)
            .agg(n=("loan_status", "count"), default_rate=("loan_status", lambda s: s.mean() * 100))
            .reindex(RATIO_ORDER)
            .dropna(subset=["n"])
            .reset_index()
        )
        ratio_agg["n_int"] = ratio_agg["n"].astype(int)
        ratio_agg["is_high_risk"] = ratio_agg["default_rate"] >= avg_default_pct

        fig_ratio = px.bar(
            ratio_agg,
            x="cicilan_pct_label",
            y="default_rate",
            color="is_high_risk",
            color_discrete_map={False: "#0EA5E9", True: "#EA580C"},
            text=ratio_agg.apply(lambda r: f"{r['default_rate']:.1f}%<br>(n={r['n_int']:,})", axis=1),
            labels={
                "cicilan_pct_label": "Proporsi Cicilan terhadap Pendapatan",
                "default_rate": "Persentase Gagal Bayar (%)",
                "is_high_risk": "Di atas rata-rata",
            },
            title="Dampak Rasio Cicilan terhadap Risiko Gagal Bayar",
        )
        fig_ratio.add_hline(
            y=avg_default_pct,
            line_dash="dash",
            line_color="#475569",
            annotation_text=f"Rata-rata: {avg_default_pct:.1f}%",
            annotation_position="top left",
        )
        fig_ratio.update_traces(textposition="outside", cliponaxis=False)
        fig_ratio.update_layout(
            showlegend=False,
            plot_bgcolor=PLOT_BG,
            paper_bgcolor=PAPER_BG,
            font=dict(color=TEXT_COLOR),
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor=GRID_COLOR, rangemode="tozero"),
            margin=dict(t=55, b=40, l=40, r=20),
        )
        st.plotly_chart(fig_ratio, use_container_width=True)
        st.markdown(
            '<div class="chart-note">Memperlihatkan titik kenaikan risiko saat porsi cicilan terhadap pendapatan semakin besar.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    col_left2, col_right2 = st.columns(2)

    with col_left2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        hm_pivot = filtered_df.pivot_table(
            index="loan_grade",
            columns="home_label",
            values="loan_status",
            aggfunc=["count", "mean"],
            observed=False,
        )
        grades_present = [g for g in GRADE_ORDER if g in filtered_df["loan_grade"].unique()]
        homes_present = [h for h in HOME_MAP.values() if h in filtered_df["home_label"].unique()]

        z_vals, text_vals = [], []
        for g in grades_present:
            row_z, row_t = [], []
            for h in homes_present:
                cnt = (
                    hm_pivot["count"].loc[g, h]
                    if (g in hm_pivot["count"].index and h in hm_pivot["count"].columns)
                    else 0
                )
                if pd.isna(cnt) or cnt < 20:
                    row_z.append(np.nan)
                    row_t.append("n<20")
                else:
                    rate = hm_pivot["mean"].loc[g, h] * 100
                    row_z.append(round(float(rate), 1))
                    row_t.append(f"{rate:.1f}% (n={int(cnt)})")
            z_vals.append(row_z)
            text_vals.append(row_t)

        fig_hm = go.Figure(
            data=go.Heatmap(
                z=z_vals,
                x=homes_present,
                y=grades_present,
                text=text_vals,
                texttemplate="%{text}",
                colorscale="YlOrRd",
                colorbar=dict(title="Gagal Bayar (%)"),
                hoverongaps=False,
            )
        )
        fig_hm.update_layout(
            title="Matriks Gagal Bayar: Grade Pinjaman vs. Status Rumah",
            xaxis_title="Status Kepemilikan Rumah",
            yaxis_title="Grade Pinjaman",
            plot_bgcolor=PLOT_BG,
            paper_bgcolor=PAPER_BG,
            font=dict(color=TEXT_COLOR),
            margin=dict(t=55, b=40, l=40, r=20),
        )
        st.plotly_chart(fig_hm, use_container_width=True)
        st.markdown(
            '<div class="chart-note">Sel dengan jumlah observasi kurang dari 20 baris ditandai <code>n&lt;20</code> demi kehati-hatian statistik.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right2:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        fig_box = px.box(
            filtered_df,
            x="status_label",
            y="loan_int_rate_clean",
            color="status_label",
            color_discrete_map={"Lancar": "#2563EB", "Gagal bayar": "#DC2626"},
            labels={
                "status_label": "Status Pinjaman",
                "loan_int_rate_clean": "Suku Bunga Pinjaman (%)",
            },
            title="Sebaran Suku Bunga: Pinjaman Lancar vs. Gagal Bayar",
        )
        fig_box.update_layout(
            showlegend=False,
            plot_bgcolor=PLOT_BG,
            paper_bgcolor=PAPER_BG,
            font=dict(color=TEXT_COLOR),
            xaxis=dict(showgrid=False),
            yaxis=dict(gridcolor=GRID_COLOR),
            margin=dict(t=55, b=40, l=40, r=20),
        )
        st.plotly_chart(fig_box, use_container_width=True)
        st.markdown(
            '<div class="chart-note">Membandingkan nilai tengah (median) dan sebaran suku bunga antara pinjaman lancar dan gagal bayar.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)


# ------------------------------------------
# TAB 2: DATA QUALITY & PLATFORM HEALTH
# ------------------------------------------
with tab_dq:
    st.markdown('<div class="section-heading">🧪 Ringkasan Eksekusi Pipeline Kualitas Data</div>', unsafe_allow_html=True)
    q1, q2, q3, q4 = st.columns(4)
    q1.metric("Baris Duplikat Terdeteksi", f"{dq_summary['duplicate_rows']:,}")
    q2.metric("Anomali Usia (<17 / >100)", f"{dq_summary['age_anomalies']:,}")
    q3.metric("Anomali Lama Kerja", f"{dq_summary['emp_anomalies']:,}")
    q4.metric("Null Suku Bunga (Raw)", f"{dq_summary['null_rate_raw']:,}")

    st.markdown('<div class="section-heading">📋 Kelengkapan Data per Kolom (Sumber Mentah)</div>', unsafe_allow_html=True)
    st.dataframe(completeness_df, use_container_width=True, hide_index=True)

    st.markdown('<div class="section-heading">🚫 Log Baris Dikarantina (`quarantine_credit_errors`)</div>', unsafe_allow_html=True)
    if quarantine_df.empty:
        st.info("Tidak ada baris yang dikarantina.")
    else:
        st.dataframe(
            quarantine_df[
                [
                    "record_token",
                    "dq_issue",
                    "person_age",
                    "person_income",
                    "person_emp_length",
                    "loan_amnt",
                    "loan_int_rate",
                    "loan_status",
                ]
            ].head(100),
            use_container_width=True,
            hide_index=True,
        )
        csv_quarantine = quarantine_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Unduh Seluruh Log Karantina (CSV)",
            data=csv_quarantine,
            file_name="quarantine_credit_errors.csv",
            mime="text/csv",
        )


# ------------------------------------------
# TAB 3: SAMPEL DATA & GOVERNANCE
# ------------------------------------------
with tab_data:
    st.markdown('<div class="section-heading">🗂️ Lapisan Konsumsi Terkurasi (`curated_credit_mart`)</div>', unsafe_allow_html=True)
    if mask_pii_view:
        st.markdown(
            '<span class="badge-info">Mode Aman Aktif: Pendapatan eksak disamarkan ke kuartil</span>',
            unsafe_allow_html=True,
        )
        display_cols = [
            "record_token",
            "loan_grade",
            "home_label",
            "intent_label",
            "income_segment",
            "loan_amnt",
            "loan_int_rate_clean",
            "loan_percent_income",
            "status_label",
            "int_rate_imputed_flag",
        ]
    else:
        display_cols = [
            "record_token",
            "person_age",
            "person_income",
            "home_label",
            "person_emp_length_clean",
            "intent_label",
            "loan_amnt",
            "loan_int_rate_clean",
            "loan_percent_income",
            "status_label",
        ]

    st.dataframe(filtered_df[display_cols].head(200), use_container_width=True, hide_index=True)

    csv_clean = filtered_df[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Unduh Data Terfilter (CSV)",
        data=csv_clean,
        file_name="curated_credit_risk_filtered.csv",
        mime="text/csv",
    )