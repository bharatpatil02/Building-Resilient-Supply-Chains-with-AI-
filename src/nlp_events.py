import pandas as pd

EVENT_KEYWORDS = {
    "flood": "Weather Disruption",
    "storm": "Weather Disruption",
    "strike": "Labor Disruption",
    "delay": "Logistics Delay",
    "shutdown": "Operational Shutdown"
}

LOCATIONS = ["Mumbai", "Chennai", "Dubai", "Delhi"]

def extract_event_info(text):
    text_lower = text.lower()

    detected_event = "Unknown"
    for keyword, label in EVENT_KEYWORDS.items():
        if keyword in text_lower:
            detected_event = label
            break

    detected_location = "Unknown"
    for loc in LOCATIONS:
        if loc.lower() in text_lower:
            detected_location = loc
            break

    severity = "Medium"
    if "flood" in text_lower or "storm" in text_lower or "shutdown" in text_lower:
        severity = "High"
    elif "delay" in text_lower:
        severity = "Low"

    return detected_event, detected_location, severity

def process_disruptions():
    df = pd.read_csv("data/disruptions.csv")
    df[["event_type", "location", "severity"]] = df["text"].apply(
        lambda x: pd.Series(extract_event_info(x))
    )
    return df

if __name__ == "__main__":
    result = process_disruptions()
    print(result)