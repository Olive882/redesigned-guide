import os
import json
from datetime import datetime
from config import OUTPUT_DIR, SAVE_RESULTS


def create_output_directory():
    """Erstellt das Output-Verzeichnis, falls es nicht existiert."""
    if SAVE_RESULTS and not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)


def save_results(topic: str, results: dict) -> str:
    """Speichert Ergebnisse in eine JSON-Datei."""
    if not SAVE_RESULTS:
        return None

    create_output_directory()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{OUTPUT_DIR}/analysis_{topic.replace(' ', '_')}_{timestamp}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    return filename


def format_results(coordinator_response: str) -> str:
    """Formatiert die Ergebnisse für die Anzeige."""
    return f"\n{'='*60}\nErgebnisse der Analyse:\n{'='*60}\n{coordinator_response}\n{'='*60}\n"


def print_agent_info(agent_name: str, message: str):
    """Druckt Agenten-Nachrichten formatiert."""
    print(f"\n[{agent_name}]: {message}")
