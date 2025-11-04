import json

# Load the JSON data from the two different formats
def load_data(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

# IMPLEMENT: Convert data from format 1 into the unified format
def convert_format_1(data):
    """
    Input: data from data-1.json
    Output: transformed data in unified format (list of dicts)
    """
    unified = []
    for item in data["telemetry"]:
        unified.append({
            "deviceId": item["id"],
            "timestamp": item["time"],
            "temperature": item["metrics"]["temp"],
            "vibration": item["metrics"]["vibration"],
            "status": item["metrics"]["status"]
        })
    return unified

# IMPLEMENT: Convert data from format 2 into the unified format
def convert_format_2(data):
    """
    Input: data from data-2.json
    Output: transformed data in unified format (list of dicts)
    """
    unified = []
    for item in data["devices"]:
        unified.append({
            "deviceId": item["device"],
            "timestamp": item["timestamp"],
            "temperature": item["readings"]["temperature"],
            "vibration": item["readings"]["vibrationLevel"],
            "status": item["readings"]["machineState"]
        })
    return unified

def main():
    # Load both formats
    data1 = load_data("data-1.json")
    data2 = load_data("data-2.json")

    # Convert both into unified format
    unified1 = convert_format_1(data1)
    unified2 = convert_format_2(data2)

    # Combine both
    combined = unified1 + unified2

    # Save final output
    with open("data-output.json", "w") as f:
        json.dump(combined, f, indent=4)

    print("✅ Data combined successfully! Output saved to data-output.json")

if __name__ == "__main__":
    main()
