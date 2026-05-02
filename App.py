import streamlit as st
import pandas as pd
from src.nlp_events import process_disruptions
from src.risk_model import apply_risk_to_graph
from src.reroute import find_best_route

st.set_page_config(page_title="Supply Chain Resilience Dashboard", layout="wide")

st.title("AI-Powered Supply Chain Resilience Dashboard")
st.markdown("Real-time AI-driven decision support for supply chain disruption monitoring and resilient route recommendation.")


# Live Disruption Alerts
st.subheader("Live Disruption Alerts")
disruptions = process_disruptions()

selected_severity = st.selectbox("Filter by Severity", ["All", "High", "Medium", "Low"])

if selected_severity != "All":
    disruptions = disruptions[disruptions["severity"] == selected_severity]

st.dataframe(disruptions, use_container_width=True)


# Route Risk Overview

st.subheader("Route Risk Overview")
G = apply_risk_to_graph()

route_data = []
for u, v, data in G.edges(data=True):
    route_data.append({
        "Source": u,
        "Destination": v,
        "Cost": data["cost"],
        "Time (days)": data["time_days"],
        "Reliability": data["reliability"],
        "Risk Score": data["risk_score"]
    })

routes_df = pd.DataFrame(route_data)
st.dataframe(routes_df, use_container_width=True)

# Top Risky Routes

st.subheader("Top Risky Routes")
top_risky = routes_df.sort_values(by="Risk Score", ascending=False).head(3)
st.dataframe(top_risky, use_container_width=True)


# Route Risk Chart

chart_df = routes_df.copy()
chart_df["Route"] = chart_df["Source"] + " -> " + chart_df["Destination"]

st.subheader("Route Risk Chart")
st.bar_chart(chart_df.set_index("Route")["Risk Score"])


# Best Route Recommendation

st.subheader("Best Route Recommendation")

locations = ["Mumbai", "Chennai", "Delhi", "Dubai"]

col_a, col_b = st.columns(2)
with col_a:
    source = st.selectbox("Select Source", locations)
with col_b:
    destination = st.selectbox("Select Destination", locations, index=3)

if source != destination:
    result = find_best_route(source, destination)

    st.success("Recommended Path: " + " -> ".join(result["path"]))

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Cost", result["total_cost"])
    col2.metric("Total Time", f"{result['total_time']} days")
    col3.metric("Total Risk", result["total_risk"])
    col4.metric("Weighted Score", result["total_weight"])

    st.subheader("Decision Insight")
    if result["total_risk"] > 15:
        st.error("This route has high disruption risk. Consider stronger mitigation or alternate suppliers.")
    elif result["total_risk"] > 8:
        st.warning("This route has moderate risk. Monitor disruptions closely.")
    else:
        st.success("This route has relatively manageable risk.")

else:
    st.warning("Source and destination cannot be the same.")