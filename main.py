#!/usr/bin/env python3
"""
Multi-Agent System für intelligente Recherche und Analyse.

Dieses System nutzt mehrere spezialisierte Agenten:
- Research Agent: Recherchiert Informationen
- Analysis Agent: Bewertet und filtert Informationen
- Coordinator Agent: Koordiniert alle Agenten
"""

import sys
from agents.coordinator_agent import CoordinatorAgent
from utils import save_results, format_results, print_agent_info


def main():
    """Hauptfunktion des Multi-Agent Systems."""

    print("\n" + "="*60)
    print("MULTI-AGENT RESEARCH & ANALYSIS SYSTEM")
    print("="*60)

    # Initialisiere den Coordinator Agent
    coordinator = CoordinatorAgent()

    while True:
        print("\n")
        user_query = input("Gib ein Thema ein (oder 'quit' zum Beenden): ").strip()

        if user_query.lower() in ['quit', 'exit', 'q']:
            print_agent_info("System", "Auf Wiedersehen!")
            break

        if not user_query:
            print_agent_info("System", "Bitte gib ein Thema ein.")
            continue

        # Führe die Orchestrierung durch
        results = coordinator.orchestrate(user_query)

        # Zeige die Ergebnisse an
        print(format_results(results['final_report']))

        # Speichere die Ergebnisse optional
        filename = save_results(user_query, results)
        if filename:
            print_agent_info("System", f"Ergebnisse gespeichert in: {filename}")

        # Frage, ob weitermachen
        coordinator.reset_all()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSystem unterbrochen. Auf Wiedersehen!")
        sys.exit(0)
    except Exception as e:
        print(f"\nFehler: {e}")
        sys.exit(1)
