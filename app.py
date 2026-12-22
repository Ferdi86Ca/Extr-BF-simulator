import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# --- 1. DIZIONARIO TRADUZIONI ---
lang_dict = {
    "Italiano": {
        "title": "ROI Extrusion Strategic Advisor",
        "subtitle": "Analisi tecnico-finanziaria comparativa per linee di estrusione",
        "tech_comp": "📊 Comparazione Tecnica ed Operativa",
        "fin_comp": "💰 Performance Finanziaria (EBT & ROI)",
        "exec_kpi": "🎯 Indicatori Chiave per la Decisione (vs Standard)",
        "res_title": "📈 Dimostrazione Visiva del Valore",
        "line_a": "Linea Standard",
        "line_b": "Linea Premium",
        "line_c": "Linea Fusion",
        "notes_label": "Note del Meeting & Osservazioni Tecniche",
        "notes_placeholder": "Inserisci dettagli su formulazione, film target, esigenze del cliente...",
        "payback_label": "Payback Totale (Anni)",
        "delta_pb_label": "Delta Payback (Differenza Prezzo)",
        "cost_delay_label": "Costo dell'Inazione (al Mese)",
        "extra_ebt_label": "Extra Margine Netto Annuo",
        "crossover_title": "Cash Flow Cumulativo Extra (Orizzonte 10 Anni)",
        "waterfall_title": "Scomposizione Extra Profitto Annuo (€/anno)",
        "stack_title": "Composizione Costo Unitario (€/kg)",
        "t_prod": "Produzione Netta Annua",
        "t_oee": "Efficienza (OEE)",
        "t_2sig": "Tolleranza 2-Sigma",
        "t_scrap": "Scarto Fisiologico",
        "t_cons": "Consumo Specifico",
        "chart_years": "Anni",
        "chart_profit": "Surplus Cumulativo (€)",
        "cost_kg": "Costo Unitario Totale (€/kg)",
        "margin_t": "Margine Netto per Tonnellata (€/T)",
        "margin_yr": "Margine Netto Annuo (EBT)",
        "roi_ann": "ROI Annualizzato",
        "extra_5y": "Extra Profitto 5 Anni (vs Std)",
        "extra_10y": "Extra Profitto 10 Anni (vs Std)",
        "market_settings": "Parametri Mercato & Processo",
        "wf_base": "Margine Standard",
        "wf_out": "Extra Output & OEE",
        "wf_res": "Risparmio Resina (2-Sigma)",
        "wf_ene": "Risparmio Energia",
        "wf_scr_mnt": "Scarti & Manutenzione",
        "wf_capex": "Ammortamento & Interessi",
        "wf_final": "Margine Finale",
        "download_btn": "📥 Scarica Report Riepilogativo (.txt)"
    },
    "English": {
        "title": "ROI Extrusion Strategic Advisor",
        "subtitle": "Comparative technical & financial analysis for extrusion lines",
        "tech_comp": "📊 Technical & Operational Comparison",
        "fin_comp": "💰 Financial Performance (EBT & ROI)",
        "exec_kpi": "🎯 Key Decision Drivers (vs Standard)",
        "res_title": "📈 Visual Value Demonstration",
        "line_a": "Standard Line",
        "line_b": "Premium Line",
        "line_c": "Fusion Line",
        "notes_label": "Meeting Notes & Technical Remarks",
        "notes_placeholder": "Enter details on recipe, target film structure, customer requirements...",
        "payback_label": "Total Payback (Years)",
        "delta_pb_label": "Delta Payback (Price Gap)",
        "cost_delay_label": "Cost of Delay (per Month)",
        "extra_ebt_label": "Extra Annual Net Margin",
        "crossover_title": "Cumulative Extra Cash Flow (10-Year Horizon)",
        "waterfall_title": "Annual Extra Profit Breakdown (€/year)",
        "stack_title": "Unit Cost Breakdown (€/kg)",
        "t_prod": "Annual Net Production",
        "t_oee": "Efficiency (OEE)",
        "t_2sig": "2-Sigma Tolerance",
        "t_scrap": "Material Scrap",
        "t_cons": "Specific Consumption",
        "chart_years": "Years",
        "chart_profit": "Cumulative Surplus (€)",
        "cost_kg": "Total Unit Cost (€/kg)",
        "margin_t": "Net Margin per Ton (€/T)",
        "margin_yr": "Annual Net Margin (EBT)",
        "roi_ann": "Annualized ROI",
        "extra_5y": "5-Year Extra Profit (vs Std)",
        "extra_10y": "10-Year Extra Profit (vs Std)",
        "market_settings": "Market & Process Settings",
        "wf_base": "Standard Margin",
        "wf_out": "Extra Output & OEE",
        "wf_res": "Resin Saving (2-Sigma)",
        "wf_ene": "Energy Saving",
        "wf_scr_mnt": "Scrap & Maintenance",
        "wf_capex": "Depreciation & Interest",
        "wf_final": "Final Margin",
        "download_btn": "📥 Download Summary Report (.txt)"
    },
    "Deutsch": {
        "title": "ROI Extrusion Strategic Advisor",
        "subtitle": "Technisch-finanzielle Vergleichsanalyse für Extrusionslinien",
        "tech_comp": "📊 Technischer & Operativer Vergleich",
        "fin_comp": "💰 Finanzielle Performance (EBT & ROI)",
        "exec_kpi": "🎯 Entscheidungsfaktoren (vs. Standard)",
        "res_title": "📈 Visuelle Wertdemonstration",
        "line_a": "Standard-Linie",
        "line_b": "Premium-Linie",
        "line_c": "Fusion-Linie",
        "notes_label": "Besprechungsnotizen",
        "notes_placeholder": "Notizen eingeben...",
        "payback_label": "Gesamt-Amortisation (Jahre)",
        "delta_pb_label": "Delta-Amortisation (Aufpreis)",
        "cost_delay_label": "Verzögerungskosten (pro Monat)",
        "extra_ebt_label": "Zusätzliche Netto-Marge/Jahr",
        "crossover_title": "Kumulierter Zusatz-Cashflow (10 Jahre)",
        "waterfall_title": "Aufschlüsselung Zusatzgewinn (€/Jahr)",
        "stack_title": "Stückkostenstruktur (€/kg)",
        "t_prod": "Netto-Jahresproduktion",
        "t_oee": "Effizienz (OEE)",
        "t_2sig": "2-Sigma-Toleranz",
        "t_scrap": "Materialausschuss",
        "t_cons": "Spez. Energieverbrauch",
        "chart_years": "Jahre",
        "chart_profit": "Kumulierter Überschuss (€)",
        "cost_kg": "Gesamtstückkosten (€/kg)",
        "margin_t": "Nettomarge pro Tonne (€/T)",
        "margin_yr": "Netto-Jahresmarge (EBT)",
        "roi_ann": "Annualisierter ROI",
        "extra_5y": "5-Jahres-Zusatzgewinn",
        "extra_10y": "10-Jahres-Zusatzgewinn",
        "market_settings": "Markt- & Prozesseinstellungen",
        "wf_base": "Standard-Marge",
        "wf_out": "Mehrproduktion & OEE",
        "wf_res": "Harzeinsparung (2-Sigma)",
        "wf_ene": "Energieeinsparung",
        "wf_scr_mnt": "Ausschuss & Wartung",
        "wf_capex": "Abschreibung & Zinsen",
        "wf_final": "Endgültige Marge",
        "download_btn": "📥 Bericht herunterladen (.txt)"
    },
    "Español": {
        "title": "ROI Extrusion Strategic Advisor",
        "subtitle": "Análisis técnico-financiero comparativo para líneas de extrusión",
        "tech_comp": "📊 Comparativa Técnica y Operativa",
        "fin_comp": "💰 Rendimiento Financiero (EBT & ROI)",
        "exec_kpi": "🎯 Indicadores Clave de Decisión (vs Estándar)",
        "res_title": "📈 Demostración Visual de Valor",
        "line_a": "Línea Estándar",
        "line_b": "Línea Premium",
        "line_c": "Línea Fusion",
        "notes_label": "Notas de la Reunión",
        "notes_placeholder": "Ingrese notas...",
        "payback_label": "Payback Total (Años)",
        "delta_pb_label": "Delta Payback (Diferencia Precio)",
        "cost_delay_label": "Coste de Retraso (por Mes)",
        "extra_ebt_label": "Margen Neto Extra Anual",
        "crossover_title": "Flujo de Caja Extra Acumulado (10 Años)",
        "waterfall_title": "Desglose Beneficio Extra Anual (€/año)",
        "stack_title": "Desglose Costo Unitario (€/kg)",
        "t_prod": "Producción Neta Anual",
        "t_oee": "Eficiencia (OEE)",
        "t_2sig": "Tolerancia 2-Sigma",
        "t_scrap": "Desperdicio Material",
        "t_cons": "Consumo Específico",
        "chart_years": "Años",
        "chart_profit": "Excedente Acumulado (€)",
        "cost_kg": "Costo Unitario Total (€/kg)",
        "margin_t": "Margen Neto por Tonelada (€/T)",
        "margin_yr": "Margen Neto Anual (EBT)",
        "roi_ann": "ROI Anualizado",
        "extra_5y": "Beneficio Extra 5 Años",
        "extra_10y": "Beneficio Extra 10 Años",
        "market_settings": "Ajustes de Mercado y Proceso",
        "wf_base": "Margen Estándar",
        "wf_out": "Extra Producción & OEE",
        "wf_res": "Ahorro Resina (2-Sigma)",
        "wf_ene": "Ahorro Energía",
        "wf_scr_mnt": "Desperdicio & Mantenimiento",
        "wf_capex": "Amortización & Intereses",
        "wf_final": "Margen Final",
        "download_btn": "📥 Descargar Informe (.txt)"
    }
}

st.set_page_config(page_title="ROI Extrusion Advisor", layout="wide")
lingua = st.sidebar.selectbox("Language / Lingua", list(lang_dict.keys()), index=0)
t = lang_dict[lingua]
simbolo = "€"

# --- COLORS ---
color_a = "#636EFA"
color_b = "#00CC96"
color_c = "#AB63FA"

# --- 2. SIDEBAR: MARKET & FIXED COSTS ---
st.sidebar.header(f"🌍 {t['market_settings']}")
c_poly = st.sidebar.number_input(f"Polymer Cost ({simbolo}/kg)", value=1.50, step=0.05)
p_sell = st.sidebar.number_input(f"Selling Price ({simbolo}/kg)", value=2.00, step=0.05)
c_ene = st.sidebar.number_input(f"Energy Cost ({simbolo}/kWh)", value=0.22, step=0.01)
h_an = st.sidebar.number_input("Hours/Year", value=7500, step=250)
tol_m = st.sidebar.slider("Market Thickness Tol. (±%)", 1.0, 10.0, 6.0, step=0.5,
                          help="Tolleranza commerciale ammessa rispetto allo spessore nominale. Un 2-Sigma inferiore permette di avvicinarsi al limite minimo senza andare fuori specifica.")

st.sidebar.markdown("---")
st.sidebar.subheader("🏢 OpEx & Financial Parameters")
operator_cost = st.sidebar.number_input(f"Labor Cost / Line / Yr ({simbolo})", value=50000, step=5000)
depreciation_yrs = st.sidebar.number_input("Depreciation Period (Years)", value=5, min_value=1, max_value=15)
interest_rate = st.sidebar.number_input("Interest Rate (%)", value=3.0, step=0.5) / 100

show_fusion = st.sidebar.checkbox("Compare Fusion Line (3rd Option)", value=False)

# --- HEADER ---
st.title(t['title'])
st.caption(t['subtitle'])

# --- 3. INPUT COMPARISON ---
cols = st.columns(3 if show_fusion else 2)
with cols[0]:
    st.subheader(f"⚪ {t['line_a']}")
    ca = st.number_input("CAPEX Standard (€)", value=1500000, step=50000)
    pa = st.number_input("Output (kg/h) Std", value=400, step=10)
    oa = st.number_input("OEE (%) Std", value=83.0, step=0.5)
    sa = st.number_input("2-Sigma (%) Std", value=3.5, step=0.1)
    scra = st.number_input("Scrap (%) Std", value=2.0, step=0.1)
    ma_std = st.number_input("Maint. % Std", value=2.5, step=0.1)
    csa = st.number_input("kWh/kg Std", value=0.40, step=0.01)

with cols[1]:
    st.subheader(f"💎 {t['line_b']}")
    cp = st.number_input("CAPEX Premium (€)", value=2000000, step=50000)
    pp = st.number_input("Output (kg/h) Prem", value=440, step=10)
    op = st.number_input("OEE (%) Prem", value=87.0, step=0.5)
    sp = st.number_input("2-Sigma (%) Prem", value=1.5, step=0.1)
    scrp = st.number_input("Scrap (%) Prem", value=1.5, step=0.1)
    mp_pre = st.number_input("Maint. % Prem", value=1.5, step=0.1)
    csp = st.number_input("kWh/kg Prem", value=0.35, step=0.01)

if show_fusion:
    with cols[2]:
        st.subheader(f"🌀 {t['line_c']}")
        cf = st.number_input("CAPEX Fusion (€)", value=2200000, step=50000)
        pf = st.number_input("Output (kg/h) Fusion", value=440, step=10)
        of = st.number_input("OEE (%) Fusion", value=87.0, step=0.5)
        sf = st.number_input("2-Sigma (%) Fusion", value=1.5, step=0.1)
        scrf = st.number_input("Scrap (%) Fusion", value=1.5, step=0.1)
        mf_fus = st.number_input("Maint. % Fusion", value=1.5, step=0.1)
        csf = st.number_input("kWh/kg Fusion", value=0.28, step=0.01)
        c_poly_f = st.number_input(f"Polymer Cost Fusion ({simbolo}/kg)", value=1.35, step=0.05)
else:
    c_poly_f = c_poly

# --- 4. CALCULATIONS ---
def get_metrics(p, o, s, scr, cs, m, cap, cost_p):
    gross_kg = p * h_an * (o / 100)
    net_kg = gross_kg * (1 - scr / 100)
    ton = net_kg / 1000
    
    # Efficienza materia prima grazie al controllo 2-Sigma rispetto alla tolleranza di mercato
    mat_eff = 1 - (tol_m - s) / 100
    
    cost_poly_tot = gross_kg * cost_p * mat_eff
    cost_ene_tot = gross_kg * cs * c_ene
    cost_maint_tot = cap * (m / 100)
    cost_labor_tot = operator_cost
    depreciation = cap / depreciation_yrs
    interest = cap * interest_rate
    
    revenue = net_kg * p_sell
    total_opex = cost_poly_tot + cost_ene_tot + cost_maint_tot + cost_labor_tot + depreciation + interest
    marg = revenue - total_opex
    
    ckg = total_opex / net_kg if net_kg > 0 else 0
    marg_t = marg / ton if ton > 0 else 0
    cash_flow_yr = marg + depreciation
    pb = cap / cash_flow_yr if cash_flow_yr > 0 else 0
    
    return {
        "gross_kg": gross_kg,
        "net_kg": net_kg,
        "ton": ton,
        "marg": marg,
        "marg_t": marg_t,
        "ckg": ckg,
        "pb": pb,
        "cash_flow_yr": cash_flow_yr,
        "depreciation": depreciation,
        "interest": interest,
        "cost_poly_tot": cost_poly_tot,
        "cost_ene_tot": cost_ene_tot,
        "cost_maint_tot": cost_maint_tot,
        "cost_labor_tot": cost_labor_tot,
        "mat_eff": mat_eff,
        "cap": cap,
        "cost_p": cost_p,
        "cs": cs,
        "scr": scr
    }

res_a = get_metrics(pa, oa, sa, scra, csa, ma_std, ca, c_poly)
res_b = get_metrics(pp, op, sp, scrp, csp, mp_pre, cp, c_poly)
if show_fusion:
    res_c = get_metrics(pf, of, sf, scrf, csf, mf_fus, cf, c_poly_f)

# Funzione scomposizione delta per Waterfall Chart (Target vs Standard)
def get_delta_breakdown(base, target):
    # 1. Effetto Output/OEE (a parità di marginalità unitaria Standard)
    std_unit_margin = (base["marg"] + base["depreciation"] + base["interest"] + base["cost_labor_tot"] + base["cost_maint_tot"]) / base["net_kg"]
    delta_out = (target["net_kg"] - base["net_kg"]) * std_unit_margin
    
    # 2. Risparmio Resina (effetto 2-Sigma + eventuale ricetta Fusion su volumi target)
    base_resin_per_net_kg = base["cost_poly_tot"] / base["net_kg"]
    target_resin_per_net_kg = target["cost_poly_tot"] / target["net_kg"]
    delta_res = (base_resin_per_net_kg - target_resin_per_net_kg) * target["net_kg"]
    
    # 3. Risparmio Energia (su volumi target)
    base_ene_per_net_kg = base["cost_ene_tot"] / base["net_kg"]
    target_ene_per_net_kg = target["cost_ene_tot"] / target["net_kg"]
    delta_ene = (base_ene_per_net_kg - target_ene_per_net_kg) * target["net_kg"]
    
    # 4. Differenza Manutenzione
    delta_mnt = base["cost_maint_tot"] - target["cost_maint_tot"]
    
    # 5. Differenza Ammortamento + Interessi
    delta_capex = (base["depreciation"] + base["interest"]) - (target["depreciation"] + target["interest"])
    
    # Riallineamento arrotondamento residuo su output
    calc_sum = base["marg"] + delta_out + delta_res + delta_ene + delta_mnt + delta_capex
    delta_out += (target["marg"] - calc_sum)
    
    return delta_out, delta_res, delta_ene, delta_mnt, delta_capex

# --- 5. EXECUTIVE KPI CARDS (DELTA VS STANDARD) ---
st.markdown("---")
st.subheader(t['exec_kpi'])

def render_kpi_row(line_name, emoji, base, target):
    extra_ebt = target["marg"] - base["marg"]
    extra_cf = target["cash_flow_yr"] - base["cash_flow_yr"]
    delta_capex = target["cap"] - base["cap"]
    delta_pb_yrs = delta_capex / extra_cf if extra_cf > 0 else 0
    delta_pb_months = delta_pb_yrs * 12
    cost_delay_mo = extra_ebt / 12 if extra_ebt > 0 else 0
    
    st.markdown(f"**{emoji} {line_name} vs {t['line_a']}**")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(t['extra_ebt_label'], f"+{extra_ebt:,.0f} €", f"{((target['marg']/base['marg'])-1)*100:+.1f}%" if base['marg'] > 0 else None)
    k2.metric(t['delta_pb_label'], f"{delta_pb_months:.1f} mesi" if lingua == "Italiano" else f"{delta_pb_months:.1f} mo", f"{delta_pb_yrs:.2f} yrs")
    k3.metric(t['cost_delay_label'], f"{cost_delay_mo:,.0f} €/m", delta="- Ritardo ROI" if lingua == "Italiano" else "- ROI Delay", delta_color="inverse")
    k4.metric("Extra Output / Anno", f"+{target['ton'] - base['ton']:,.0f} ton")
