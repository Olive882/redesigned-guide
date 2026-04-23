from agents.base_agent import BaseAgent
from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from config import COORDINATOR_AGENT_PROMPT
from utils import print_agent_info


class CoordinatorAgent(BaseAgent):
    """Coordinator Agent - Koordiniert die Kommunikation zwischen allen Agenten."""

    def __init__(self):
        super().__init__(
            name="Coordinator Agent",
            system_prompt=COORDINATOR_AGENT_PROMPT
        )
        self.research_agent = ResearchAgent()
        self.analysis_agent = AnalysisAgent()

    def orchestrate(self, user_query: str) -> dict:
        """
        Orchestriert den kompletten Workflow von Recherche bis Analyse.

        Args:
            user_query: Die Anfrage des Nutzers

        Returns:
            Dictionary mit allen Ergebnissen
        """
        print_agent_info(self.name, f"Empfange Anfrage: {user_query}")

        # Step 1: Research Phase
        print("\n" + "="*60)
        print("PHASE 1: RECHERCHE")
        print("="*60)

        research_findings = self.research_agent.research_topic(user_query)

        # Step 2: Deep Research (optional)
        focus_area = self._determine_focus_area(user_query)
        if focus_area:
            print_agent_info(self.name, f"Führe Vertiefung durch zu: {focus_area}")
            deep_findings = self.research_agent.deep_research(user_query, focus_area)
            combined_findings = f"{research_findings}\n\nVERTIEFTE ANALYSE:\n{deep_findings}"
        else:
            combined_findings = research_findings

        # Step 3: Analysis Phase
        print("\n" + "="*60)
        print("PHASE 2: ANALYSE")
        print("="*60)

        analysis_results = self.analysis_agent.analyze_findings(
            combined_findings,
            user_query
        )

        # Step 4: Summary Phase
        print("\n" + "="*60)
        print("PHASE 3: ZUSAMMENFASSUNG")
        print("="*60)

        summary = self.analysis_agent.summarize(analysis_results)

        # Step 5: Final Coordination
        print_agent_info(self.name, "Finalisiere Ergebnisse")

        final_response = self._create_final_report(user_query, analysis_results, summary)

        return {
            "query": user_query,
            "research_findings": research_findings,
            "analysis": analysis_results,
            "summary": summary,
            "final_report": final_response
        }

    def _determine_focus_area(self, topic: str) -> str:
        """
        Bestimmt einen Fokusbereich basierend auf dem Thema.

        Args:
            topic: Das Thema

        Returns:
            Fokusbereich als String oder None
        """
        focus_prompt = f"""Basierend auf dem Thema "{topic}",
        welcher spezifische Fokusbereich würde die tiefste Analyse ermöglichen?
        Antworte mit EINEM Wort oder kurzer Phrase. Falls nicht relevant, antworte mit "NONE"."""

        response = self.call_claude(focus_prompt).strip()
        return None if response == "NONE" else response

    def _create_final_report(self, query: str, analysis: str, summary: str) -> str:
        """
        Erstellt einen finalen, strukturierten Report.

        Args:
            query: Die ursprüngliche Anfrage
            analysis: Die Analyse
            summary: Die Zusammenfassung

        Returns:
            Finaler Report als String
        """
        report_prompt = f"""Erstelle einen professionellen Final Report mit folgenden Komponenten:

ORIGINAL ANFRAGE: {query}

ANALYSE DETAILS: {analysis}

EXECUTIVE SUMMARY: {summary}

Formatiere den Report mit:
- Klaren Headings und Unterüberschriften
- Bullet Points für Schlüsselpunkte
- Einer klaren "Nächste Schritte" Sektion
- Einer Vertrauensbewertung (Low/Medium/High)

Der Report sollte 1-2 Seiten umfassen."""

        response = self.call_claude(report_prompt)
        return response

    def reset_all(self):
        """Setzt alle Agenten zurück."""
        self.reset_conversation()
        self.research_agent.reset_conversation()
        self.analysis_agent.reset_conversation()
        print_agent_info(self.name, "Alle Agenten zurückgesetzt")
