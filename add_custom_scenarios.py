import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
scenarios_dir = os.path.join(base_dir, "scenarios")
os.makedirs(scenarios_dir, exist_ok=True)
custom_scenarios_file = os.path.join(scenarios_dir, "custom_scenarios.json")


def load_custom_scenarios(file_path=custom_scenarios_file):
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        print("Warning: custom_scenarios.json has invalid JSON; starting with an empty list.")
        return []


def save_custom_scenarios(scenarios, file_path=custom_scenarios_file):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(scenarios, f, indent=2)


def add_custom_scenario():
    scenarios = load_custom_scenarios()

    if scenarios == []:
        id = 0
    else:
        id = len(scenarios)

    valid_events = {"kill", "save"}

    event = input("Event (kill, save): ").strip().lower()
    while event not in valid_events:
        print("Invalid event.")
        event = input("Event (kill, save): ").strip().lower()

    event_text = input("Enter what happened in the event (use {victim} if needed)")


    scenarios.append({
        "id" : id,
        "event": event,
        "event_text": event_text
    })


    save_custom_scenarios(scenarios)

add_custom_scenario()

