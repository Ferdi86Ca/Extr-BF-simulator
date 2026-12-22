import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import numpy as np

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(
    page_title="Extrusion Blown Film Simulator",
    layout="wide"
)

st.title("🏭 Simulatore Costi & ROI - Linea Estrusione Film in Bolla")
st.markdown("Confronto tecnico-economico tra configurazione **Standard**, **Premium** e **Fusion (Bivite)**.")

# --- SIDEBAR: PARAMETRI GLOBALI & FINANZIARI ---
with st.sidebar:
    st.header("⚙️ Parametri Economici & Globali")
    poly_cost_base = st.number_input("Polymer Cost Base (€/kg)", value=1.50, step=0.05, format="%.2f")
    selling_price = st.number_input("Selling Price (€/kg)", value=2.00, step=0.05, format="%.2f")
    energy_cost = st.number_input("Energy Cost (€/kWh)", value=0.22, step=0.01, format="%.2f")
    hours_year = st.number_input("Hours/Year", value=7500, step=100)
    tol_pct = st.slider("Market Thickness Tol. (±%)", min_value=1.0, max_value=10.0, value=5.0, step=0.5,
                        help="Tolleranza di spessore richiesta dal mercato. Un 2-Sigma più basso consente il downgauging (risparmio polimero).")
    
    st.markdown("---")
    st.header("🏢 OpEx & Financial Parameters")
    labor_cost_yr = st.number_input("Labor Cost / Line / Yr (€)", value=50000, step=5000)
    depreciation_yrs = st.number_input("Depreciation Period (Years)", value=5, min_value=1, max_value=15, step=1)
    interest_rate = st.number_input("Interest Rate (%)", value=3.00, step=0.25, format="%.2f")
    
    compare_fusion = st.checkbox("Compare Fusion Line (3rd Option)", value=True)

# --- INPUT PRINCIPALI DELLE LINEE (3 COLONNE) ---
st.subheader("📋 Parametri Tecnici delle Linee")
col_std, col_prem, col_fus = st.columns(3)

with col_std:
    st.markdown("### 🔵 Standard")
    capex_std = st.number_input("CAPEX Std (€)", value=1500000, step=50000)
    output_std = st.number_input("Output Std (kg/h)", value=400, step=10)
    oee_std = st.number_input("OEE (%) Std", value=83.00, step=0.5, format="%.2f")
    sigma_std = st.number_input("2-Sigma (%) Std", value=3.50, step=0.1, format="%.2f")
    scrap_std = st.number_input("Scrap (%) Std", value=2.00, step=0.1, format="%.2f")
    maint_std = st.number_input("Maint. % Std", value=2.50, step=0.1, format="%.2f")
    kwh_std = st.number_input("kWh/kg Std", value=0.40, step=0.01, format="%.2f")

with col_prem:
    st.markdown("### 🟢 Premium")
    capex_prem = st.number_input("CAPEX Prem (€)", value=1900000, step=50000)
    output_prem = st.number_input("Output Prem (kg/h)", value=440, step=10)
    oee_prem = st.number_input("OEE (%) Prem", value=87.00, step=0.5, format="%.2f")
    sigma_prem = st.number_input("2-Sigma (%) Prem", value=1.50, step=0.1, format="%.2f")
    scrap_prem = st.number_input("Scrap (%) Prem", value=1.50, step=0.1, format="%.2f")
    maint_prem = st.number_input("Maint. % Prem", value=1.50, step=0.1, format="%.2f")
    kwh_prem = st.number_input("kWh/kg Prem", value=0.35, step=0.01, format="%.2f")

if compare_fusion:
    with col_fus:
        st.markdown("### 🟣 Fusion (Bivite)")
        capex_fus = st.number_input("CAPEX Fusion (€)", value=2100000, step=50000)
        output_fus = st.number_input("Output Fusion (kg/h)", value=440, step=10)
        oee_fus = st.number_input("OEE (%) Fusion", value=87.00, step=0.5, format="%.2f")
        sigma_fus = st.number_input("2-Sigma (%) Fusion", value=1.50, step=0.1, format="%.2f")
        scrap_fus = st.number_input("Scrap (%) Fusion", value=1.50, step=0.1, format="%.2f")
        maint_fus = st.number_input("Maint. % Fusion", value=1.50, step=0.1, format="%.2f")
        kwh_fus = st.number_input("kWh/kg Fusion", value=0.28, step=0.01, format="%.2f")
        poly_cost_fus = st.number_input("Polymer Cost Fusion (€/kg)", value=1.35, step=0.05, format="%.2f")

# --- FUNZIONE DI CALCOLO ---
def calculate_line(name, capex, output_kgh, oee_pct, sigma_pct, scrap_pct, maint_pct, kwh_kg, poly_cost):
    # Produzione lorda e netta annua
    eff_hours = hours_year * (oee_pct / 100.0)
    gross_kg = output_kgh * eff_hours
    net_kg = gross_kg * (1.0 - scrap_pct / 100.0)
    net_ton = net_kg / 1000.0

    # Fattore di downgauging (risparmio resina grazie al miglior 2-Sigma rispetto alla tolleranza di mercato)
    # Più il 2-sigma è basso rispetto a tol_pct, meno resina extra serve per garantire lo spessore minimo
    resin_factor = 1.0 + max(0.0, (sigma_pct - tol_pct) / 100.0) if sigma_pct > tol_pct else 1.0 - ((tol_pct - sigma_pct) / 100.0) * 0.5
    resin_cost_yr = gross_kg * poly_cost * resin_factor

    # Costi operativi (OpEx)
    energy_cost_yr = gross_kg * kwh_kg * energy_cost
    maint_cost_yr = capex * (maint_pct / 100.0)
    depreciation_yr = capex / depreciation_yrs
    interest_yr = (capex / 2.0) * (interest_rate / 100.0)

    total_opex_yr = resin_cost_yr + energy_cost_yr + maint_cost_yr + labor_cost_yr
    total_cost_yr = total_opex_yr + depreciation_yr + interest_yr

    revenue_yr = net_kg * selling_price
    ebitda_yr = revenue_yr - total_opex_yr
    net_profit_yr = revenue_yr - total_cost_yr
    cost_per_kg = total_cost_yr / net_kg if net_kg > 0 else 0.0

    return {
        "name": name,
        "capex": capex,
        "ton": net_ton,
        "net_kg": net_kg,
        "resin_cost": resin_cost_yr,
        "energy_cost": energy_cost_yr,
        "maint_cost": maint_cost_yr,
        "labor_cost": labor_cost_yr,
        "depreciation": depreciation_yr,
        "interest": interest_yr,
        "total_cost": total_cost_yr,
        "revenue": revenue_yr,
        "ebitda": ebitda_yr,
        "profit": net_profit_yr,
        "cost_kg": cost_per_kg
    }

# --- ESECUZIONE CALCOLI ---
base = calculate_line("Standard", capex_std, output_std, oee_std, sigma_std, scrap_std, maint_std, kwh_std, poly_cost_base)
prem = calculate_line("Premium", capex_prem, output_prem, oee_prem, sigma_prem, scrap_prem, maint_prem, kwh_prem, poly_cost_base)

lines_results = [base, prem]
if compare_fusion:
    fus = calculate_line("Fusion (Bivite)", capex_fus, output_fus, oee_fus, sigma_fus, scrap_fus, maint_fus, kwh_fus, poly_cost_fus)
    lines_results.append(fus)
    target = fus
else:
    target = prem

# Calcolo Payback rispetto a Standard
delta_capex = target["capex"] - base["capex"]
delta_ebitda = target["ebitda"] - base["ebitda"]
payback_yrs = (delta_capex / delta_ebitda) if delta_ebitda > 0 else float("inf")
roi_pct = ((delta_ebitda) / delta_capex * 100.0) if delta_capex > 0 else 0.0

# --- INDICATORI CHIAVE (KPI) ---
st.markdown("---")
st.subheader(f"🎯 Indicatori Chiave per la Decisione ({target['name']} vs Standard)")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Delta EBITDA / Anno", f"€ {delta_ebitda:,.0f}", f"{(delta_ebitda / base['ebitda'] * 100) if base['ebitda'] else 0:+.1f}%")
k2.metric("Payback Semplice", f"{payback_yrs:.2f} anni" if np.isfinite(payback_yrs) else "N/A")
k3.metric("ROI Incrementale", f"{roi_pct:.1f} %")
k4.metric("Extra Output / Anno", f"+{target['ton'] - base['ton']:,.0f} ton")

# --- TABELLA RIEPILOGATIVA ---
st.markdown("### 📊 Confronto Economico Annuo")
df_rows = []
for r in lines_results:
    df_rows.append({
        "Configurazione": r["name"],
        "CAPEX (€)": f"€ {r['capex']:,.0f}",
        "Output Netto (ton/anno)": f"{r['ton']:,.0f}",
        "Resina (€/anno)": f"€ {r['resin_cost']:,.0f}",
        "Energia (€/anno)": f"€ {r['energy_cost']:,.0f}",
        "Manutenzione (€/anno)": f"€ {r['maint_cost']:,.0f}",
        "Costo Totale (€/kg)": f"€ {r['cost_kg']:.3f}",
        "EBITDA (€/anno)": f"€ {r['ebitda']:,.0f}",
        "Utile Netto (€/anno)": f"€ {r['profit']:,.0f}"
    })
st.dataframe(pd.DataFrame(df_rows), use_container_width=True, hide_index=True)

# --- GRAFICI PLOTLY ---
st.markdown("---")
g1, g2 = st.columns(2)

with g1:
    st.subheader("💰 Confronto EBITDA e Utile Netto (€/anno)")
    fig_fin = go.Figure()
    names = [r["name"] for r in lines_results]
    fig_fin.add_trace(go.Bar(name="EBITDA", x=names, y=[r["ebitda"] for r in lines_results], marker_color="#1f77b4"))
    fig_fin.add_trace(go.Bar(name="Utile Netto", x=names, y=[r["profit"] for r in lines_results], marker_color="#2ca02c"))
    fig_fin.update_layout(barmode="group", template="plotly_white", yaxis_title="Euro (€)")
    st.plotly_chart(fig_fin, use_container_width=True)

with g2:
    st.subheader("⚡ Ripartizione Costi Operativi (€/anno)")
    fig_cost = go.Figure()
    fig_cost.add_trace(go.Bar(name="Energia", x=names, y=[r["energy_cost"] for r in lines_results]))
    fig_cost.add_trace(go.Bar(name="Manutenzione", x=names, y=[r["maint_cost"] for r in lines_results]))
    fig_cost.add_trace(go.Bar(name="Manodopera", x=names, y=[r["labor_cost"] for r in lines_results]))
    fig_cost.add_trace(go.Bar(name="Ammortamento", x=names, y=[r["depreciation"] for r in lines_results]))
    fig_cost.update_layout(barmode="stack", template="plotly_white", yaxis_title="Euro (€)")
    st.plotly_chart(fig_cost, use_container_width=True)

# --- GRAFICO FLUSSO DI CASSA CUMULATO (5 ANNI) ---
st.subheader("📈 Flusso di Cassa Cumulato (Confronto su 10 Anni)")
years = list(range(0, 11))
fig_cf = go.Figure()
for r in lines_results:
    cf = [-r["capex"]]
    for y in range(1, 11):
        cf.append(cf[-1] + r["ebitda"])
    fig_cf.add_trace(go.Scatter(x=years, y=cf, mode="lines+markers", name=r["name"]))

fig_cf.add_hline(y=0, line_dash="dash", line_color="red")
fig_cf.update_layout(template="plotly_white", xaxis_title="Anni", yaxis_title="Cash Flow Cumulato (€)")
st.plotly_chart(fig_cf, use_container_width=True)
