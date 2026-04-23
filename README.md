# Multi-Agent Research & Analysis System

Ein intelligentes Python-System mit mehreren spezialisierten Claude AI-Agenten für Recherche und Datenanalyse.

## 📋 Systemarchitektur

### Drei spezialisierte Agenten:

1. **Research Agent** (`agents/research_agent.py`)
   - Führt gründliche Recherchen durch
   - Identifiziert wichtige Aspekte eines Themas
   - Erstellt Recherchezusammenfassungen
   - Kann tiefere Analysen zu spezifischen Bereichen durchführen

2. **Analysis Agent** (`agents/analysis_agent.py`)
   - Bewertet die Qualität von Informationen
   - Filtert irrelevante oder falsche Inhalte
   - Führt Fact-Checking durch
   - Erstellt prägnante Zusammenfassungen

3. **Coordinator Agent** (`agents/coordinator_agent.py`)
   - Orchestriert den Workflow zwischen allen Agenten
   - Empfängt Nutzereingaben
   - Koordiniert Recherche und Analyse
   - Erstellt finale Reports

## 🏗️ Projektstruktur

```
├── main.py                      # Einstiegspunkt - starte hier!
├── config.py                    # Konfiguration & API-Keys
├── utils.py                     # Hilfsfunktionen
├── requirements.txt             # Python Dependencies
├── .env.example                 # Beispiel für Environment-Variablen
├── agents/
│   ├── __init__.py
│   ├── base_agent.py           # Basis-Klasse für alle Agenten
│   ├── research_agent.py       # Research Agent
│   ├── analysis_agent.py       # Analysis Agent
│   └── coordinator_agent.py    # Coordinator Agent
└── results/                     # Speicherort für Analyseergebnisse
```

## 🚀 Installation & Start

### Schritt 1: Installation vorbereiten

```bash
# Gehe in das Projektverzeichnis
cd /path/to/redesigned-guide

# Erstelle eine .env Datei
cp .env.example .env
```

### Schritt 2: API-Key einrichten

Öffne `.env` und füge deinen Claude API-Key ein:

```
CLAUDE_API_KEY=sk-ant-dein-api-key-hier
```

Du erhältst deinen API-Key von: https://console.anthropic.com/

### Schritt 3: Dependencies installieren

```bash
pip install -r requirements.txt
```

### Schritt 4: Programm starten

```bash
python main.py
```

## 📝 Was macht jede Datei?

### `main.py`
- **Einstiegspunkt** des Systems
- Präsentiert eine Benutzeroberfläche
- Akzeptiert Themen/Fragen vom Nutzer
- Koordiniert mit dem Coordinator Agent
- Speichert Ergebnisse optional in JSON-Dateien
- Bietet eine Loop zum mehrfach Hintereinander abfragen

### `config.py`
- Lädt Umgebungsvariablen aus `.env`
- Definiert Claude Model und API-Keys
- Enthält System Prompts für alle Agenten
- Zentraler Ort für alle Konfigurationseinstellungen

### `utils.py`
- **Hilfsfunktionen** für das gesamte System:
  - `create_output_directory()`: Erstellt Results-Ordner
  - `save_results()`: Speichert Ergebnisse als JSON
  - `format_results()`: Formatiert Output für Anzeige
  - `print_agent_info()`: Konsolen-Output mit Agent-Namen

### `agents/base_agent.py`
- **Basis-Klasse** für alle Agenten
- Verwaltet Claude API Verbindung
- Hält Conversation History
- Bietet `call_claude()` Methode für alle Agenten
- Standardisiert Agent-Verhalten

### `agents/research_agent.py`
- **Spezialisierter Agent für Recherche**
- Methode `research_topic()`: Grundlegende Recherche
- Methode `deep_research()`: Tiefere Analyse
- Nutzt Prompting um strukturierte Rechercheergebnisse zu erzeugen

### `agents/analysis_agent.py`
- **Spezialisierter Agent für Analyse**
- Methode `analyze_findings()`: Bewertet Forschungsergebnisse
- Methode `fact_check()`: Überprüft Aussagen
- Methode `summarize()`: Erstellt kurze Zusammenfassungen
- Filtert irrelevante Informationen

### `agents/coordinator_agent.py`
- **Zentrale Koordination** aller Agenten
- Methode `orchestrate()`: Hauptworkflow
  - Startet Research Phase (Research Agent)
  - Startet Analysis Phase (Analysis Agent)
  - Erstellt Final Report (selbst)
  - Gibt strukturiertes Ergebnis-Dictionary zurück

### `.env.example`
- **Template für Umgebungsvariablen**
- Zeigt, welche Keys benötigt werden
- NICHT ins Git committen - `.env` ist lokal

### `requirements.txt`
- Liste aller Python Dependencies
- `anthropic`: Claude API SDK
- `requests`: HTTP Library
- `python-dotenv`: Environment Variablen laden

## 🔄 Wie arbeitet das System?

1. **User Input**: Nutzer gibt Thema ein (z.B. "Künstliche Intelligenz 2025")
2. **Koordination**: Coordinator Agent empfängt die Anfrage
3. **Recherche**: Research Agent wird aktiviert → generiert Rechercheplannach
4. **Vertiefung**: Bei Bedarf Deep Research zu spezifischem Fokusbereich
5. **Analyse**: Analysis Agent bewertet die Ergebnisse
6. **Zusammenfassung**: Kurze Zusammenfassung wird erstellt
7. **Report**: Coordinator erstellt finalen professionellen Report
8. **Speicherung**: Ergebnisse werden optional als JSON gespeichert

## 💾 Ergebnisse

Alle Ergebnisse werden in `results/` gespeichert als JSON:

```json
{
  "query": "Künstliche Intelligenz",
  "research_findings": "...",
  "analysis": "...",
  "summary": "...",
  "final_report": "..."
}
```

## 🛠️ Erweiterungsmöglichkeiten

- [ ] Echte Web-Search Integration (SerpAPI, DuckDuckGo)
- [ ] Datenbankintegration für historische Daten
- [ ] Weitere spezialisierte Agenten (Sentiment Analysis, Visualization)
- [ ] Export zu PDF/Word
- [ ] Multi-Language Support
- [ ] Caching von häufigen Abfragen

## 🔐 Sicherheit

- API-Keys werden in `.env` gespeichert (nicht ins Git!)
- `.gitignore` sollte `.env` enthalten
- Keine sensiblen Daten im Code

## ⚡ Performance-Tipps

- Das System nutzt Claude Opus 4.7 (beste Qualität, nicht schneller)
- Für schnellere Ergebnisse: Ändere `CLAUDE_MODEL` in `config.py` zu `claude-sonnet-4-6`
- Conversation History wächst mit jeder Abfrage - nutze `coordinator.reset_all()`

## 📞 Troubleshooting

**"API Key Error"**
- Überprüfe, dass `.env` existiert und den richtigen Key hat
- Starte das Programm neu

**"Module not found"**
- Stelle sicher, dass `pip install -r requirements.txt` ausgeführt wurde

**"Timeout"**
- Claude braucht manchmal länger für komplexe Analysen
- Versuche es später erneut

---

**Viel Erfolg mit dem Multi-Agent System!** 🚀
