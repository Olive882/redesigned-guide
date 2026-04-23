from agents.base_agent import BaseAgent
from config import ANALYSIS_AGENT_PROMPT
from utils import print_agent_info


class AnalysisAgent(BaseAgent):
    """Analysis Agent - Bewertet und filtert Informationen nach Qualität."""

    def __init__(self):
        super().__init__(
            name="Analysis Agent",
            system_prompt=ANALYSIS_AGENT_PROMPT
        )

    def analyze_findings(self, research_findings: str, topic: str) -> str:
        """
        Analysiert und bewertet Forschungsergebnisse.

        Args:
            research_findings: Rohforschungsergebnisse
            topic: Das ursprüngliche Thema

        Returns:
            Bewertete und gefilterte Analyse als String
        """
        print_agent_info(self.name, "Beginne Analyse der Findings")

        analysis_prompt = f"""Analysiere die folgenden Forschungsergebnisse zum Thema "{topic}":

FORSCHUNGSERGEBNISSE:
{research_findings}

Führe folgende Analysen durch:

1. QUALITÄTSBEWERTUNG:
   - Bewerte die Glaubwürdigkeit der Quellen (1-10)
   - Identifiziere mögliche Bias oder Lücken

2. FILTERUNG:
   - Identifiziere die 5 wertvollsten Insights
   - Markiere irrelevante oder veraltete Informationen

3. ZUSAMMENFASSUNG:
   - Fasse die wichtigsten Erkenntnisse zusammen
   - Strukturiere nach Relevanz

4. KONTEXT:
   - Wo passt dies in den größeren Kontext?
   - Welche neuen Fragen entstehen?

Präsentiere die Ergebnisse strukturiert mit klaren Headings."""

        response = self.call_claude(analysis_prompt)

        print_agent_info(self.name, "Analyse abgeschlossen")
        return response

    def fact_check(self, statement: str) -> str:
        """
        Überprüft die Glaubwürdigkeit einer Aussage.

        Args:
            statement: Zu überprüfende Aussage

        Returns:
            Fact-Check Ergebnis als String
        """
        check_prompt = f"""Überprüfe die Glaubwürdigkeit der folgenden Aussage:

AUSSAGE: {statement}

Analysiere:
1. Ist dies faktisch korrekt?
2. Auf welcher Grundlage basiert dies?
3. Gibt es gegensätzliche Meinungen oder Daten?
4. Wie hoch ist dein Vertrauen in diese Aussage? (1-10)

Sei kritisch und objektiv."""

        response = self.call_claude(check_prompt)
        return response

    def summarize(self, detailed_analysis: str, max_length: int = 500) -> str:
        """
        Erstellt eine prägnante Zusammenfassung.

        Args:
            detailed_analysis: Detaillierte Analyse
            max_length: Maximale Länge der Zusammenfassung

        Returns:
            Kurze Zusammenfassung als String
        """
        summary_prompt = f"""Erstelle eine prägnante Zusammenfassung der folgenden Analyse
(maximal {max_length} Zeichen):

DETAILLIERTE ANALYSE:
{detailed_analysis}

Konzentriere dich auf:
- Die 3 wichtigsten Erkenntnisse
- Praktische Implikationen
- Call-to-action falls relevant

Sei prägnant und präzise."""

        response = self.call_claude(summary_prompt)
        return response
