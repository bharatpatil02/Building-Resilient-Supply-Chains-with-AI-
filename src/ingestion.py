import pandas as pd

def load_data():
    suppliers = pd.read_csv("data/suppliers.csv")
    routes = pd.read_csv("data/routes.csv")
    disruptions = pd.read_csv("data/disruptions.csv")
    return suppliers, routes, disruptions

if __name__ == "__main__":
    suppliers, routes, disruptions = load_data()
    print("Suppliers:")
    print(suppliers)
    print("\nRoutes:")
    print(routes)
    print("\nDisruptions:")
    print(disruptions)