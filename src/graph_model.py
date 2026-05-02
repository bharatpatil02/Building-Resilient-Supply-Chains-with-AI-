import pandas as pd
import networkx as nx

def build_supply_chain_graph():
    routes = pd.read_csv("data/routes.csv")

    G = nx.Graph()

    for _, row in routes.iterrows():
        G.add_edge(
            row["source"],
            row["destination"],
            route_id=row["route_id"],
            cost=row["cost"],
            time_days=row["time_days"],
            reliability=row["reliability"],
            risk_score=0
        )

    return G

if __name__ == "__main__":
    G = build_supply_chain_graph()
    print("Nodes:", G.nodes())
    print("Edges:")
    for u, v, data in G.edges(data=True):
        print(u, "->", v, data)