"""SpaceGuard V2 — interface de supervision du backend académique existant."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path(__file__).resolve().parent / "assets"
sys.path.insert(0, str(ROOT))

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from spaceguard.channel import SCENARIOS
from spaceguard.simulation import run
from spaceguard.evaluation import campaign
from spaceguard.protocol import canonical, decode
from spaceguard.security import DEMO_KEY, sign, verify, AuthenticationError

st.set_page_config(page_title="SpaceGuard | Mission Control", layout="wide", initial_sidebar_state="expanded")
st.markdown("<style>" + (ASSETS / "style.css").read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)

CYAN, BLUE, RED, AMBER, MUTED = "#55D8C7", "#74BAFF", "#FF8580", "#F6C45E", "#9CB2C6"
LABELS = {"normal":"Nominal", "loss":"Perte de trame", "duplicate":"Duplication", "replay":"Rejeu / ancienne séquence", "corruption":"Altération HMAC", "outage":"Coupure de liaison"}
PAGES = ["Vue mission", "Télémétrie", "Communication", "Sécurité", "Laboratoire IA", "Validation"]
EVENT_LABELS = {"GAP":"Séquence(s) manquante(s)", "DUPLICATE":"Duplication", "OLD_SEQUENCE":"Ancienne séquence", "BAD_HMAC":"HMAC invalide", "TIMEOUT":"Expiration du délai", "RECOVERY":"Reprise", "MALFORMED":"Trame malformée", "UNEXPECTED_SESSION":"Session inattendue"}
FEATURES = {"mean_latency_ms":"Latence moyenne (ms)", "jitter_ms":"Jitter (ms)", "mean_interval_s":"Intervalle moyen (s)", "loss_ratio":"Taux de pertes"}

@st.cache_data(show_spinner=False)
def img_uri(name: str) -> str:
    path = ASSETS / name
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

def pct(value, precision=1):
    return "—" if value is None else f"{100*value:.{precision}f} %".replace(".", ",")

def md(content):
    st.markdown(content, unsafe_allow_html=True)

def brand():
    md('<div class="sg-brand"><div class="sg-emblem">SG</div><div><div class="sg-brandtitle">SpaceGuard</div><div class="sg-brandsub">Mission systems</div></div></div>')

def heading(title: str, desc: str, label: str):
    md(f'<div class="sg-pagehead"><div><div class="sg-kicker">{escape(label)}</div><h1>{escape(title)}</h1><p>{escape(desc)}</p></div><span class="sg-pill">BANC DE SIMULATION</span></div>')

def section(title, desc=None):
    st.subheader(title)
    if desc: st.caption(desc)

def hero(result):
    uri = img_uri("cubesat.jpg")
    label = LABELS[result["scenario"]]
    status = "Transmission nominale" if not any(e["severity"] == "ALERT" for e in result["events"]) else "Anomalie détectée"
    md(f'<div class="sg-hero" style="background-image:linear-gradient(90deg,rgba(5,15,26,.98) 0%,rgba(7,20,31,.88) 32%,rgba(8,19,32,.18) 75%),url({uri})"><div><div class="sg-kicker">CUBESAT-01 · {escape(result["transport"])}</div><h2>{escape(status)}</h2><p>Scénario : {escape(label)}. Suivi de la télémétrie, de l’intégrité et de la disponibilité des messages.</p></div><span class="sg-credit">NASA · CubeSat éjecté depuis l’ISS, photo de référence</span></div>')

def stat(label,value,detail=""):
    md(f'<div class="sg-stat"><div class="sg-label">{escape(str(label))}</div><strong>{escape(str(value))}</strong><small>{escape(str(detail))}</small></div>')

def picture_card(photo, title, text, credit):
    uri=img_uri(photo)
    md(f'<div class="sg-photocard"><img src="{uri}" alt="{escape(title)}"><div><h3>{escape(title)}</h3><p>{escape(text)}</p><p class="credit">{escape(credit)}</p></div></div>')

def plot(fig, height=285, title=None, xlabel=None, ylabel=None, legend=True):
    fig.update_layout(template="plotly_dark", height=height,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Arial, sans-serif",color="#cfdfef",size=12),
        margin=dict(l=24,r=14,t=35 if title else 15,b=25),
        title=dict(text=title,x=0,font=dict(size=15,color="#e8f2fa")) if title else None,
        legend=dict(orientation="h",y=1.13,x=0.0,font=dict(size=11)),
        showlegend=legend, hoverlabel=dict(bgcolor="#14283d",font_color="#fff"))
    fig.update_xaxes(title_text=xlabel, gridcolor="#243c50", linecolor="#345062", zeroline=False, automargin=True)
    fig.update_yaxes(title_text=ylabel, gridcolor="#243c50", linecolor="#345062", zeroline=False, automargin=True)
    return fig

def chart(fig, key):
    st.plotly_chart(fig, width="stretch", config={"displaylogo":False, "responsive":True}, key=key)

def accepted_df(result):
    rows=[{"sequence":p["sequence"],"time_s":p["time_s"],"minute_orbite":(p["sequence"]-1)*10,**p["payload"]} for p in result["telemetry"]]
    return pd.DataFrame(rows)

def telemetry_fig(result, field, label, color, rng=None, eclipse=True):
    data=accepted_df(result).set_index("sequence").reindex(range(1,result["sent"]+1))
    x=[(i-1)*10 for i in data.index]
    fig=go.Figure(go.Scatter(x=x,y=data[field],mode="lines+markers",connectgaps=False,name=label, line=dict(color=color,width=2.7),marker=dict(size=5),
        hovertemplate="Temps orbital %{x} min<br>"+label+": %{y:.3f}<extra></extra>"))
    if eclipse:
        for start in range(0, max(x)+1, 95):
            if start+59<max(x):
                fig.add_vrect(x0=start+59,x1=min(start+95,max(x)), fillcolor="#526FA0",opacity=.15,line_width=0,layer="below")
    plot(fig, height=285,title=label,xlabel="Temps orbital accéléré (min)",legend=False)
    if rng: fig.update_yaxes(range=rng)
    return fig

def event_table(result, cutoff=None):
    events=[e for e in result["events"] if cutoff is None or e["time_s"]<cutoff or (cutoff>=result["sent"] and e["time_s"]<=cutoff)]
    if not events:
        st.success("Aucun événement détecté dans cette fenêtre.")
        return
    df=pd.DataFrame([{"Temps (s)":e["time_s"],"Code":e["code"],"Séquence":e.get("sequence"),"Niveau":e["severity"],"Description":e["detail"]} for e in events])
    st.dataframe(df,width="stretch",hide_index=True)

def packet_flow(result):
    c=img_uri("cubesat.jpg"); g=img_uri("ground_station.jpg")
    md(f'<div class="sg-link"><div class="node"><img src="{c}" alt="CubeSat"><div><b>CUBESAT-01</b><small>NASA · image de référence</small></div></div><div class="wire"><b>Télémétrie protégée</b><div class="line"></div>{escape(result["transport"])}<br>Canal expérimental</div><div class="node"><img src="{g}" alt="Antenne station sol"><div><b>Station au sol</b><small>NASA · Wallops Island</small></div></div></div>')

def confusion(m,key,title):
    # Lignes = réel; colonnes = prédit.
    z=[[m["tp"],m["fn"]],[m["fp"],m["tn"]]]
    fig=go.Figure()
    for i in range(2):
        for j in range(2):
            fig.add_shape(type="rect",x0=j-.47,x1=j+.47,y0=i-.47,y1=i+.47,
                          fillcolor="#16453e" if i==j else "#472a35",line=dict(color="#33877c" if i==j else "#a55660"))
            fig.add_annotation(x=j,y=i,text=f"<b>{z[i][j]}</b><br>{[['TP','FN'],['FP','TN']][i][j]}",showarrow=False,font=dict(size=18,color="#f1f7ff"))
    plot(fig,height=250,title=title,legend=False)
    fig.update_xaxes(range=[-.5,1.5],tickvals=[0,1],ticktext=["Anormal","Normal"],title="Prédit",showgrid=False)
    fig.update_yaxes(range=[1.5,-.5],tickvals=[0,1],ticktext=["Anormal","Normal"],title="Réel",showgrid=False)
    chart(fig,key)

def metric_comparison(ml,base):
    names=["Précision","Rappel","F1-score","Faux positifs"]
    keys=["precision","recall","f1","false_positive_rate"]
    fig=go.Figure()
    for label, data, color in [("Isolation Forest",ml,BLUE),("Seuils",base,CYAN)]:
        vals=[None if data[k] is None else data[k]*100 for k in keys]
        fig.add_bar(name=label,x=names,y=vals,marker_color=color,text=[f"{v:.1f} %" if v is not None else "—" for v in vals],
                    textposition="auto",textfont=dict(color="#071320"))
    plot(fig,height=300,title="Comparaison sur le même jeu de test",legend=True)
    fig.update_layout(barmode="group",margin=dict(l=25,r=10,t=65,b=35))
    fig.update_yaxes(range=[0,108],ticksuffix="%")
    return fig

# Session state: explicit simulation runs; navigating does not reset reports.
if "sg_result" not in st.session_state:
    st.session_state.sg_result=run("normal",count=20,seed=42,udp=False)
    st.session_state.sg_run_id=1
    st.session_state.sg_config={"scenario":"normal","count":20,"seed":42,"udp":False}
if "sg_ml" not in st.session_state: st.session_state.sg_ml=None
if "sg_report" not in st.session_state: st.session_state.sg_report=None
if "sg_campaign_settings" not in st.session_state: st.session_state.sg_campaign_settings=None

with st.sidebar:
    brand()
    st.caption("ENET’Com · Ingénierie spatiale")
    page=st.radio("Navigation",PAGES,index=0,label_visibility="collapsed")
    st.divider()
    st.markdown("**Configuration de la mission**")
    cfg=st.session_state.sg_config
    with st.form("mission_controls"):
        scenario=st.selectbox("Scénario",SCENARIOS,index=SCENARIOS.index(cfg["scenario"]),format_func=LABELS.get)
        count=st.slider("Trames émises",8,60,cfg["count"])
        udp=st.toggle("Activer UDP local",value=cfg["udp"],help="Datagrammes via localhost. Les délais restent virtuels.")
        seed=st.number_input("Graine de simulation",0,9999,cfg["seed"],step=1)
        start=st.form_submit_button("Exécuter la mission",type="primary",width="stretch")
    if start:
        try:
            updated=run(scenario,count=count,seed=int(seed),udp=udp)
        except (OSError,ValueError) as exc:
            st.error(f"Simulation non exécutée : {exc}")
        else:
            st.session_state.sg_result=updated
            st.session_state.sg_run_id+=1
            st.session_state.sg_config={"scenario":scenario,"count":count,"seed":int(seed),"udp":udp}
    current=st.session_state.sg_config
    st.caption(f"Session affichée : {LABELS[current['scenario']]} · {current['count']} trames · graine {current['seed']}")
    st.divider()
    st.caption("Prototype académique indépendant. Temps simulé, aucune liaison réelle.")

result=st.session_state.sg_result
alerts=[e for e in result["events"] if e["severity"]=="ALERT"]
data=accepted_df(result)
last=data.iloc[-1]
config=st.session_state.sg_config

if page=="Vue mission":
    heading("Centre de contrôle", "Supervision de mission, télémétrie et sécurité de la liaison descendante.", "01 / Mission overview")
    hero(result)
    cols=st.columns(4)
    with cols[0]: stat("Trames émises",result["sent"],"Messages originaux")
    with cols[1]: stat("Datagrammes reçus",result["received"],"Doublons inclus")
    with cols[2]: stat("Trames acceptées",pct(result["accepted_ratio"]),f'{result["accepted"]} nouvelles trames')
    with cols[3]: stat("Alertes",len(alerts),"Événements distincts")
    a,b=st.columns([1.15,1])
    with a:
        section("État des sous-systèmes", "Dernière télémétrie authentifiée et acceptée.")
        c,d=st.columns(2)
        c.metric("Charge batterie",f"{last['battery_soc_pct']:.1f} %")
        d.metric("Température",f"{last['temperature_c']:.1f} °C")
        c.metric("Tension",f"{last['battery_voltage_v']:.2f} V")
        d.metric("Erreur de pointage",f"{last['pointing_error_deg']:.3f}°")
        st.caption(f"Phase : {'ensoleillement' if last['sunlight'] else 'éclipse'} · OBC : {last['mode']}")
    with b:
        section("Charge de référence", "Courbe sur la mission simulée.")
        chart(telemetry_fig(result,"battery_soc_pct","Charge (%)",CYAN,[0,105]),"overview_soc")
    section("Journal de mission")
    event_table(result)

elif page=="Télémétrie":
    heading("Télémétrie satellitaire","Mesures acceptées par la station au sol. Les zones bleues indiquent l’éclipse du modèle.","02 / Satellite bus")
    cols=st.columns(4)
    with cols[0]: picture_card("solar_panel.jpg","EPS","Batterie · tension · production","NASA · panneau solaire THEMIS")
    with cols[1]: picture_card("thermal.jpg","TCS","Température du satellite","NASA/JPL-Caltech · NISAR")
    with cols[2]: picture_card("adcs.jpg","ADCS","Erreur de pointage","NASA/JPL-Caltech · Europa Clipper")
    with cols[3]: picture_card("obc.jpg","OBC","Mode de fonctionnement","NASA · CubeSat FUTABA")
    a,b=st.columns(2)
    with a: chart(telemetry_fig(result,"battery_soc_pct","Charge batterie (%)",CYAN,[0,105]),"soc")
    with b: chart(telemetry_fig(result,"temperature_c","Température (°C)",AMBER,[15,35]),"temp")
    c,d=st.columns(2)
    with c: chart(telemetry_fig(result,"solar_power_w","Puissance solaire (W)",BLUE,[0,18]),"solar")
    with d: chart(telemetry_fig(result,"pointing_error_deg","Erreur de pointage (°)",CYAN,[0,.5]),"pointing")
    c,d=st.columns(2)
    with c: chart(telemetry_fig(result,"battery_voltage_v","Tension batterie (V)",BLUE,[6.5,8.5]),"voltage")
    with d:
        st.subheader("Données et hypothèses")
        st.metric("Mode OBC",last["mode"])
        st.write("Orbite pédagogique : 95 min, dont 59 min au Soleil et 36 min en éclipse. Le modèle ne simule pas la dynamique de vol.")
        st.caption("1 seconde simulée de communication correspond à 10 minutes d’orbite. Les trames rejetées ou absentes créent des ruptures dans les courbes.")
    with st.expander("Consulter les mesures utiles"):
        st.dataframe(data,width="stretch",hide_index=True)
        st.download_button("Exporter télémétrie CSV",data.to_csv(index=False),"telemetrie.csv","text/csv")

elif page=="Communication":
    heading("Laboratoire de transmission","Observer le canal, les réceptions et les rejets sans modifier le backend.","03 / Communication")
    packet_flow(result)
    st.write("")
    cur=st.slider("Lecture progressive — émissions affichées",1,result["sent"],result["sent"],key=f'cursor_{st.session_state.sg_run_id}')
    shown=result["timeline"][:cur]
    cols=st.columns(3)
    cols[0].metric("Émissions",cur); cols[1].metric("Datagrammes reçus",sum(r["received"] for r in shown)); cols[2].metric("Trames acceptées",sum(r["accepted"] for r in shown))
    section("Séquences du canal", "Les cases représentent un instant d’émission, pas nécessairement l’identité des datagrammes reçus.")
    tiles=[]
    for row in result["timeline"]:
        q=row["sequence"]; r=row["received"]; v=row["accepted"]
        if q>cur: css,detail="pending","—"
        elif r==0: css,detail="bad","Abs."
        elif v==0: css,detail="bad","Rejet"
        elif r>1: css,detail="warn","+1"
        else: css,detail="good","OK"
        tiles.append(f'<div class="sg-slot sg-{css}">{q:02d}<small>{detail}</small></div>')
    md('<div class="sg-strip">'+"".join(tiles)+'</div>')
    st.caption("OK : nouvelle trame acceptée · Abs. : aucune livraison · Rejet : aucune acceptation · +1 : livraison supplémentaire · — : étape non encore affichée")
    frame=pd.DataFrame(shown)
    fig=go.Figure()
    fig.add_bar(x=frame.sequence,y=frame.received,name="Reçus",marker_color=BLUE)
    fig.add_bar(x=frame.sequence,y=frame.accepted,name="Acceptés",marker_color=CYAN)
    plot(fig,height=270,xlabel="Séquence émise",ylabel="Datagrammes",legend=True)
    fig.update_layout(barmode="group",margin=dict(l=20,r=15,t=39,b=30)); fig.update_yaxes(dtick=1)
    chart(fig,"communication")
    section("Journal synchronisé avec la lecture")
    event_table(result,cur)

elif page=="Sécurité":
    heading("Centre de sécurité","Vérifier l’intégrité, l’authenticité et l’ordre des messages.","04 / Security")
    cols=st.columns(3)
    cols[0].metric("Alertes HMAC",sum(e["code"]=="BAD_HMAC" for e in alerts))
    cols[1].metric("Séquences répétées / anciennes",sum(e["code"] in ("DUPLICATE","OLD_SEQUENCE") for e in alerts))
    cols[2].metric("Pertes / coupures",sum(e["code"] in ("GAP","TIMEOUT") for e in alerts))
    section("Démonstration cryptographique indépendante", "Reconstituer une trame acceptée puis altérer localement son contenu. Cette expérience ne change pas les résultats de mission.")
    # Copy of the authenticated body from the existing mission, excluding metadata ajoutée par le récepteur.
    orig={k:v for k,v in result["telemetry"][0].items() if k!="time_s"}
    original=sign(orig,DEMO_KEY)
    envelope=decode(original)
    tampered=st.toggle("Modifier artificiellement la température",key="tamper_v2")
    if tampered:
        envelope["body"]["payload"]["temperature_c"]+=60
    packet=canonical(envelope)
    received_tag=envelope["hmac"]
    calculated=hmac.new(DEMO_KEY,canonical(envelope["body"]),hashlib.sha256).hexdigest()
    try:
        verify(packet,DEMO_KEY); verified=True
    except AuthenticationError:
        verified=False
    a,b=st.columns(2)
    with a:
        st.metric("Température originale",f'{orig["payload"]["temperature_c"]:.3f} °C')
        st.caption("HMAC reçu"); st.code(received_tag,language="text")
    with b:
        st.metric("Température reçue",f'{envelope["body"]["payload"]["temperature_c"]:.3f} °C')
        st.caption("HMAC recalculé"); st.code(calculated,language="text")
    if verified: st.success("Authentification réussie — trame acceptée dans cette expérience.")
    else: st.error("BAD_HMAC — trame altérée rejetée.")
    st.caption("Clé partagée de démonstration publique. Le HMAC authentifie, il ne chiffre pas. Les rejets anti-rejeu reposent sur l’état de la session.")
    with st.expander("Structure JSON de la trame"):
        st.json(envelope,expanded=False)
    section("Événements constatés dans la mission")
    event_table(result)

elif page=="Laboratoire IA":
    heading("Laboratoire d’anomalies","Expérience indépendante sur fenêtres synthétiques ; aucune prédiction en temps réel des trames UDP.","05 / Machine learning")
    a,b,c=st.columns(3)
    with a: stat("Entraînement","400","Fenêtres normales")
    with b: stat("Test nominal","180","Fenêtres indépendantes")
    with c: stat("Test anormal","60","Fenêtres indépendantes")
    with st.container(border=True):
        section("Isolation Forest", "Apprentissage d’un comportement statistique normal, comparaison à des seuils fixes.")
        st.write("Variables : "+ " · ".join(FEATURES.values()))
        if st.button("Entraîner et évaluer",type="primary",key="train_v2"):
            try:
                from spaceguard.learning import analyse
                with st.spinner("Entraînement et évaluation sur 240 fenêtres de test…"):
                    st.session_state.sg_ml=analyse()
            except ImportError as exc:
                st.error(f"Dépendance IA manquante : {exc}. Installer requirements-ml.txt.")
    m=st.session_state.sg_ml
    if m is None:
        st.info("Lancer l’expérience pour afficher les métriques et les matrices de confusion.")
    else:
        ml=m["isolation_forest"]; baseline=m["threshold_baseline"]
        a,b,c,d=st.columns(4)
        a.metric("F1 · Isolation Forest",pct(ml["f1"]))
        b.metric("Rappel · Isolation Forest",pct(ml["recall"]))
        c.metric("F1 · Seuils",pct(baseline["f1"]))
        d.metric("Rappel · Seuils",pct(baseline["recall"]))
        chart(metric_comparison(ml,baseline),"ml_compare")
        a,b=st.columns(2)
        with a: confusion(ml,"ml_matrix","Isolation Forest")
        with b: confusion(baseline,"baseline_matrix","Règles par seuils")
        if ml["f1"] is not None and baseline["f1"] is not None:
            if baseline["f1"]>ml["f1"]:
                st.info("Dans cette expérience synthétique, les seuils obtiennent un meilleur F1-score. Nous ne revendiquons pas une supériorité du Machine Learning.")
            elif baseline["f1"]<ml["f1"]:
                st.info("Dans cette expérience synthétique, Isolation Forest obtient un meilleur F1-score. Aucune généralisation à la télémétrie réelle n’est démontrée.")
            else: st.info("Les méthodes obtiennent le même F1-score dans cette expérience.")
        with st.expander("Résultats techniques et données brutes"):
            st.json(m,expanded=False)
        st.download_button("Exporter les métriques IA (JSON)",json.dumps(m,indent=2,ensure_ascii=False),"spaceguard_ml.json","application/json")

else:
    heading("Validation expérimentale","Campagne reproductible, métriques par essai complet et rapports exportables.","06 / Verification")
    with st.form("campaign_v2"):
        a,b=st.columns(2)
        repeats=a.slider("Répétitions par scénario",1,10,5)
        via_udp=b.checkbox("Campagne UDP locale",value=True)
        submit=st.form_submit_button("Lancer la campagne",type="primary")
    if submit:
        with st.spinner("Exécution des six scénarios…"):
            try: st.session_state.sg_report=campaign(repeats,udp=via_udp)
            except (OSError,ValueError) as exc: st.error(f"Campagne non terminée : {exc}")
            else: st.session_state.sg_campaign_settings={"repeats":repeats,"udp":via_udp}
    r=st.session_state.sg_report
    if r is None:
        st.info("Lancer la campagne pour calculer les performances. Aucun résultat n’est simulé dans l’interface.")
    else:
        rs=st.session_state.sg_campaign_settings; m=r["metrics"]; rows=pd.DataFrame(r["rows"])
        st.caption(f"Campagne affichée : {rs['repeats']} répétitions × 6 scénarios · {'UDP local' if rs['udp'] else 'canal virtuel'} · unité : essai")
        cols=st.columns(4)
        cols[0].metric("Essais",r["trials"]); cols[1].metric("Rappel",pct(m["recall"])); cols[2].metric("F1-score",pct(m["f1"])); cols[3].metric("Faux positifs",pct(m["false_positive_rate"]))
        a,b=st.columns([1,1.25])
        with a: confusion(m,"campaign_matrix","Détection par essai")
        with b:
            section("Classe primaire attendue")
            st.metric("Correspondance",pct(r["primary_match_rate"]))
            st.caption("Une alerte secondaire (GAP après altération ou interruption) reste journalisée. La métrique binaire distingue tout essai anormal d’un essai normal.")
            summary=rows.groupby("scenario",sort=False).agg(Essais=("scenario","size"),Correspondances=("primary_detected","sum")).reset_index()
            summary["scenario"]=summary["scenario"].map(LABELS)
            st.dataframe(summary,width="stretch",hide_index=True)
        with st.expander("Détails de chaque essai",expanded=True):
            st.dataframe(rows,width="stretch",hide_index=True)
        c,d=st.columns(2)
        c.download_button("Exporter CSV",rows.to_csv(index=False),"spaceguard_campaign.csv","text/csv")
        d.download_button("Exporter JSON",json.dumps(r,indent=2,ensure_ascii=False),"spaceguard_campaign.json","application/json")
        st.caption("Les perturbations sont déterministes. Une performance parfaite sur ces essais locaux ne démontre pas une performance réelle en orbite.")

md('<div class="sg-foot">SpaceGuard · Bilel Abid &amp; Wissem Ammar · Projet académique ENET’Com · Images NASA / NASA-JPL-Caltech (support du cours), sans affiliation officielle.</div>')
