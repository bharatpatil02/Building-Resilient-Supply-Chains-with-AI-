import pandas as pd
from src.graph_model import build_supply_chain_graph
from src.nlp_events import process_disruptions

SEVERITY_SCORES = {
    "Low": 2,
    "Medium": 5,
    "High": 8
}

def apply_risk_to_graph():
    G = build_supply_chain_graph()
    disruptions = process_disruptions()

    for _, row in disruptions.iterrows():
        affected_location = row["location"]
        severity = row["severity"]
        risk_value = SEVERITY_SCORES.get(severity, 1)

        if affected_location in G.nodes:
            for neighbor in G.neighbors(affected_location):
                G[affected_location][neighbor]["risk_score"] += risk_value

    return G

if __name__ == "__main__":
    G = apply_risk_to_graph()
    print("Updated Route Risks:")
    for u, v, data in G.edges(data=True):
        print(f"{u} -> {v} | Risk Score: {data['risk_score']} | Cost: {data['cost']} | Time: {data['time_days']}")