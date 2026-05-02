import networkx as nx
from src.risk_model import apply_risk_to_graph

def add_total_weight(G):
    for u, v, data in G.edges(data=True):
        cost = data["cost"]
        time_days = data["time_days"]
        risk_score = data["risk_score"]

        total_weight = cost + (time_days * 100) + (risk_score * 200)
        G[u][v]["total_weight"] = total_weight

        print(f"{u} -> {v} | Cost={cost}, Time={time_days}, Risk={risk_score}, Total={total_weight}")

    return G

def find_best_route(source, destination):
    G = apply_risk_to_graph()
    G = add_total_weight(G)

    best_path = nx.shortest_path(G, source=source, target=destination, weight="total_weight")

    total_cost = 0
    total_time = 0
    total_risk = 0
    total_weight = 0

    for i in range(len(best_path) - 1):
        u = best_path[i]
        v = best_path[i + 1]
        edge_data = G[u][v]

        total_cost += edge_data["cost"]
        total_time += edge_data["time_days"]
        total_risk += edge_data["risk_score"]
        total_weight += edge_data["total_weight"]

    return {
        "path": best_path,
        "total_cost": total_cost,
        "total_time": total_time,
        "total_risk": total_risk,
        "total_weight": total_weight
    }

if __name__ == "__main__":
    source = "Mumbai"
    destination = "Dubai"

    result = find_best_route(source, destination)

    print("\nBest Route Recommendation")
    print("Path:", " -> ".join(result["path"]))
    print("Total Cost:", result["total_cost"])
    print("Total Time:", result["total_time"], "days")
    print("Total Risk:", result["total_risk"])
    print("Final Weighted Score:", result["total_weight"])