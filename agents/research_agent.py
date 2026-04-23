from agents.base_agent import BaseAgent
from config import RESEARCH_AGENT_PROMPT
from utils import print_agent_info


class ResearchAgent(BaseAgent):
    """Research Agent - Recherchiert und sammelt Informationen zu Themen."""

    def __init__(self):
        super().__init__(
            name="Research Agent",
            system_prompt=RESEARCH_AGENT_PROMPT
        )

    def research_topic(self, topic: str) -> str:
        """
        Führt eine Recherche zu einem Thema durch.

        Args:
            topic: Das zu recherchierende Thema

        Returns:
            Rechercheergebnisse als String
        """
        print_agent_info(self.name, f"Starte Recherche zu: {topic}")

        research_prompt = f"""Führe eine gründliche Recherche zum folgenden Thema durch:

THEMA: {topic}

Bitte:
1. Identifiziere die 5 wichtigsten Aspekte dieses Themas
2. Beschreibe, welche Quellen du nutzen würdest (spekulativ)
3. Formuliere 3-4 Schlüsselfragen, die beantwortet werden sollten
4. Skizziere eine Recherchestrategie

Strukturiere deine Antwort klar mit Überschriften und Bullet Points."""

        response = self.call_claude(research_prompt)

        print_agent_info(self.name, "Recherche abgeschlossen")
        return response

    def deep_research(self, topic: str, focus_area: str) -> str:
        """
        Führt eine tiefergehende Recherche durch.

        Args:
            topic: Das Hauptthema
            focus_area: Ein spezifischer Fokusbereich

        Returns:
            Tiefere Rechercheergebnisse als String
        """
        follow_up_prompt = f"""Vertiefe deine Analyse zum Bereich: {focus_area}

Konzentriere dich auf:
- Aktuelle Entwicklungen (2024-2025)
- Experten und Thought Leaders in diesem Bereich
- Praktische Anwendungsbeispiele
- Potenzielle Herausforderungen und Kontroversen

Präsentiere die Ergebnisse in strukturierter Form."""

        response = self.call_claude(follow_up_prompt)
        return response
