<img src="assets/banner.png" width="100%" alt="ellmos-tests Banner">

# ellmos-tests

> Strukturiertes B/O/E-Testframework für LLM-Betriebssysteme, Agent-Hubs und SKILL.md-Architekturen

[English](README.md) | [Deutsch](README_de.md)

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://python.org)
[![Version](https://img.shields.io/badge/Version-0.2.1-blue)](pyproject.toml)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-green)](LICENSE)
[![Test-Definitionen](https://img.shields.io/badge/Test--Definitionen-26_B%2FO%2FE-orange)](system_diff_tests/)
[![Automatisierte Suite](https://img.shields.io/badge/Automatisierte_Suite-46_Tests-brightgreen)](tests/)
[![LLM-Ready](https://img.shields.io/badge/LLM--Ready-llms.txt_%7C_SKILL.md-blueviolet)](llms.txt)
[![Sicherheit: RunAsInvoker](https://img.shields.io/badge/Sicherheit-RunAsInvoker-blue)](SECURITY.md)
[![Datenschutz: Zero Egress](https://img.shields.io/badge/Datenschutz-Zero_Egress-blue)](THIRD_PARTY_LICENSES.md)
[![Sicherheitsmeldungen: privat](https://img.shields.io/badge/Sicherheitsmeldungen-privat-blue)](SECURITY.md)
[![Organisation: open201miles](https://img.shields.io/badge/Org-open201miles-blue)](https://github.com/open201miles)
[![Dachorganisation: open-bricks](https://img.shields.io/badge/Dach-open--bricks-blue)](https://github.com/open-bricks)

---

## Schnellnavigation

| Index | Abschnitt | Beschreibung |
|---|---|---|
| 01 | [Übersicht & Kernphilosophie](#uebersicht) | Tri-modales B/O/E-Evaluierungsframework |
| 02 | [Ziel-Personas & Anwendungsfälle](#ziel-personas) | Hohe Relevanz für Architekten und Prüfer |
| 03 | [Vergleichsmatrix](#vergleichsmatrix) | Einordnung neben Werkzeugen, die Modellausgaben bewerten |
| 04 | [Systemarchitektur-Topologie](#architektur) | 5-Ebenen-Topologiediagramm (Mermaid) |
| 05 | [Evaluierungslebenszyklus](#lebenszyklus) | Vollständiger Ausführungsablauf (Mermaid) |
| 06 | [B-Tests: Beobachtungsbatterie](#b-tests-beobachtung) | 8 automatisierte statische Prüfungen (B001–B008) |
| 07 | [O-Tests: Ausgabe- & Funktionsbatterie](#o-tests-ausgabe) | 6 statische Infrastrukturprüfungen + 2 ausführende Vertragstests |
| 08 | [E-Tests: Erfahrungs- & UX-Batterie](#e-tests-erfahrung) | 10 qualitative Aufgaben für Nutzer & LLM (E001–E010) |
| 09 | [7 Bewertungsdimensionen](#bewertungsdimensionen) | Mehrdimensionale Bewertungsmethodik (D1–D7) |
| 10 | [Ausführungsprofile](#ausfuehrungsprofile) | Maßgeschneiderte Testprofile für diverse Szenarien |
| 11 | [Feature-Mapping-DB & Synopsis](#feature-mapping-db) | SQLite 50+ Dimensionen Feature-Vergleichs-Engine |
| 12 | [Anwendungsfall-Katalog](#anwendungsfall-katalog) | Maschinenlesbarer Katalog `usecases.json` |
| 13 | [Systemklassifikation](#systemklassifikation) | Kategorien SKILL, AGENT/HUB und TEXT-OS |
| 14 | [Schnellstart & CLI-Befehlsreferenz](#schnellstart) | Installation und Befehlsreferenz |
| 15 | [Projektstruktur & Modulaufbau](#projektstruktur) | Repository-Layout und kanonische Pfade |
| 16 | [Ökosystem-Integration](#oekosystem-integration) | Verwandte Projekte aus open201miles |
| 17 | [Sicherheit](#sicherheit-und-sla) | Ausführungsmodell, Grenzen und privater Meldeweg |
| 18 | [Gesetzlicher Hinweis & Haftung](#haftungsausschluss) | Gesetzlicher Hinweis gem. § 521 BGB & MIT-Lizenz |

---

<a id="uebersicht"></a><a id="overview"></a>
## 01. Übersicht & Kernphilosophie

**ellmos-tests** ist ein standardisiertes, lokales Test- und Benchmarking-Framework, das speziell für **LLM-Betriebssysteme**, **Agent-Hubs** und **SKILL.md-Architekturen** entwickelt wurde.

Die Evaluierung autonomer Agentenumgebungen bringt Herausforderungen mit sich, die herkömmliche Unit-Tests und einfache Prompt-Evaluationen nicht abdecken können:
- **Strukturelle Integrität**: Besitzt das Agentensystem valide Manifeste, standardisierte Skill-Schemata und konsistente Ordnerstrukturen?
- **Ausgabe-Infrastruktur**: Sind die Flächen für Aufgaben, Gedächtnis, Werkzeuge, Backups, Konfiguration und Export vorhanden und wohlgeformt, und funktionieren Modul- und Stack-Resolver beim Aufruf?
- **Kognitive Nutzererfahrung**: Wie navigiert der Agent durch Arbeitsbereiche, wie reagiert er auf Syntaxfehler und wie bewältigt er Aufgabenkontexte ohne Desorientierung?

Zur Lösung dieses Problems führt `ellmos-tests` die **Tri-Modale B/O/E-Testmethodik** ein:

```
+-------------------------------------------------------------------------+
|                 TRI-MODALE B/O/E-EVALUIERUNGSMETHODIK                   |
+--------------------+---------------------+------------------------------+
| B-Tests            | O-Tests             | E-Tests                      |
| BEOBACHTUNG        | AUSGABE             | ERFAHRUNG                    |
| "Was existiert?"   | "Ist es angelegt?"  | "Wie fühlt es sich an?"      |
| 8 Statische Audits | 6 statisch + 2 live | 10 Qualitative UX-Aufgaben   |
| Automatisch        | Automatisch         | Menschlicher oder LLM-Prüfer |
+--------------------+---------------------+------------------------------+
```

Maschinenlesbare Architekturanweisungen, Fähigkeiten und Navigationspfade sind in [`llms.txt`](llms.txt) indexiert.

---

<a id="ziel-personas"></a><a id="personas"></a>
## 02. Ziel-Personas & Anwendungsfälle

`ellmos-tests` richtet sich an vier zentrale Praxis-Personas:

- **`[PERSONA-01]` LLM-OS-Architekt & Systementwickler**
  *Ziel*: Prüfung von Struktur, Gedächtnis- und Aufgaben-Infrastruktur sowie Werkzeugregistrierung komplexer Agenten-Frameworks (z. B. BACH, recludOS, Text-OS).
  *Werkzeuge*: B-Tests (B001–B008), Feature-Mapping-DB (`system_diff_tests/mapping/`), `config.py`.

- **`[PERSONA-02]` AI-Agent-Framework-Evaluator & Benchmarker**
  *Ziel*: Erzeugung vergleichbarer Werte über 7 Dimensionen (Onboarding, Navigation, Gedächtnis, Aufgaben, Kommunikation, Tools, Fehlerbehandlung).
  *Werkzeuge*: Synopsis-Generator, 7-Dimensionen-Bewertungsskala (D1–D7), Profile (`FULL`, `STANDARD`).

- **`[PERSONA-03]` Autonome Agenten-QA & CI/CD-Ingenieur**
  *Ziel*: Integration deterministischer Smoke-Tests und Regressionsbatterien in automatisierte GitHub Actions-Pipelines ohne externe API-Kosten oder Ratenbegrenzung.
  *Werkzeuge*: Battery-Runner (`tests/run_batteries.py`), `release_smoke`-Batterie, 46 automatisierte Regressions- und Vertragstests.

- **`[PERSONA-04]` Enterprise-LLM-Integrator & Compliance-Auditor**
  *Ziel*: Erste Bestandsaufnahme von Drittanbieter-Modulen: externe Importe, fest verdrahtete Pfade, Dokumentationslücken sowie Modul- und Stack-Kataloge. Das ist kein Sicherheits- oder Lizenzaudit.
  *Werkzeuge*: `B005_documentation_check.py`, `B007_dependencies.py`, `O007_module_findability.py`, `O008_stack_composition.py`.

---

<a id="vergleichsmatrix"></a><a id="comparative-matrix"></a>
## 03. Vergleichsmatrix gegenüber Alternativen

`ellmos-tests` betrachtet das **System um das Modell herum**: Dateien, Dokumentation, Register und Abläufe. Promptfoo, DeepEval und Inspect AI bewerten **Modell- oder Agentenausgaben**. Sie beantworten eine andere Frage und lassen sich gut mit diesem Projekt kombinieren.

| Aspekt | ellmos-tests | Promptfoo | DeepEval | Inspect AI |
|---|---|---|---|---|
| **Prüfgegenstand** | Ordner eines SKILL.md-Systems oder Agent-Hubs | Prompts, Modelle, RAG-Pipelines | LLM-Anwendungen und Agenten | Modelle und Agenten anhand von Aufgaben |
| **Modell nötig** | Für B-/O-Tests nicht; E-Tests brauchen ein LLM oder einen Menschen | Ja, für Modellbewertungen | Ja, für LLM-bewertete Metriken | Ja |
| **Lokale Modelle** | Für B-/O-Tests nicht relevant | Unterstützt, z. B. [Ollama](https://www.promptfoo.dev/docs/providers/ollama/) | Unterstützt, z. B. [Ollama](https://deepeval.com/integrations/models/ollama) | Unterstützt, z. B. [Ollama, vLLM](https://inspect.aisi.org.uk/providers.html) |
| **Laufzeit** | Python-Standardbibliothek | Node.js | Python-Pakete | Python-Pakete |

Die Angaben zu anderen Projekten folgen deren öffentlicher Dokumentation, geprüft am 2026-12-21. Produktnamen gehören ihren jeweiligen Inhabern; es besteht keine Verbindung zu ihnen. Korrekturen sind als Issue willkommen.

---

<a id="architektur"></a><a id="architecture"></a>
## 04. Systemarchitektur-Topologie

Das Diagramm veranschaulicht die 5-Ebenen-Architektur von `ellmos-tests`:

```mermaid
flowchart TD
    subgraph Target["Zu testende Zielsysteme"]
        T1["SKILL.md Fähigkeiten<br/>(Einzelne Skill-Module)"]
        T2["Agent Hubs<br/>(Tool-Registries & Workflows)"]
        T3["Vollständige LLM-Betriebssysteme<br/>(BACH, recludOS, Text-OS)"]
    end

    subgraph Framework["ellmos-tests Kernframework"]
        CF1["Konfigurations- & Pfadauflöser<br/>(config.py)"]
        CF2["Battery-Runner & Profil-Engine<br/>(run_batteries.py / test_runner.py)"]
        CF3["Test-Dispatcher<br/>(run_all.py / run_external.py)"]
    end

    subgraph Battery["B / O / E Tri-Modale Testbatterie"]
        B1["B-Tests (Beobachtung)<br/>Statische Prüfung: B001–B008"]
        B2["O-Tests (Ausgabe)<br/>Infrastruktur O001–O006, Live-Verträge O007–O008"]
        B3["E-Tests (Erfahrung)<br/>Evaluative Aufgaben: E001–E010"]
    end

    subgraph Analytics["Evaluierungs- & Analyse-Engine"]
        A1["SQLite Feature-Mapping-DB<br/>(50+ Dimensionen, schema.sql)"]
        A2["Synopsis-Generator<br/>(Systemübergreifender Vergleich)"]
        A3["7-Dimensionen-Qualitätsscore<br/>(D1 Onboarding .. D7 Fehlerbehandlung)"]
    end

    subgraph Outputs["Prüfberichte & Artefakte"]
        O1["JSON- / Markdown-Berichte<br/>(Git-ignorierte Testergebnisse)"]
        O2["Use-Case-Abdeckungsmatrix<br/>(usecases.json Synchronisation)"]
        O3["CI / CD Status-Badges<br/>(Automatisches Regressions-Gate)"]
    end

    Target --> Framework
    Framework --> Battery
    Battery --> Analytics
    Analytics --> Outputs
```

---

<a id="lebenszyklus"></a><a id="lifecycle"></a>
## 05. Evaluierungslebenszyklus & Ablauf

Das Sequenzdiagramm stellt die End-to-End-Ausführung einer Evaluierung dar:

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Entwickler / Prüfer
    participant Runner as Test Runner (run_all.py)
    participant Engine as B/O/E Battery Engine
    participant Target as Zielsystem / Hub
    participant DB as SQLite Feature DB
    participant Report as Synopsis Generator

    Dev->>Runner: Testprofil starten (z. B. STANDARD oder FULL)
    Runner->>Runner: Konfiguration und Pfad validieren
    Runner->>Engine: Beobachtungsphase starten (B-Tests)
    Engine->>Target: Dateiinventar, Nomenklatur, Dokumentation scannen (B001-B008)
    Target-->>Engine: Dateibaum und Manifestdaten zurückgeben
    Engine->>Runner: B-Testergebnisse aggregieren

    Runner->>Engine: Ausgabephase starten (O-Tests)
    Engine->>Target: Dateien zu Aufgaben, Gedächtnis, Tools, Backup, Config, Export prüfen (O001-O006)
    Engine->>Target: Modul- und Stack-Resolver aufrufen, falls vorhanden (O007-O008)
    Target-->>Engine: Dateibelege, Resolver-Stdout, Exit-Codes
    Engine->>Runner: O-Testergebnisse aggregieren

    opt Subjektive Erfahrungsbewertung (E-Tests)
        Runner->>Engine: Evaluative Aufgabenstellungen abrufen (E001-E010)
        Engine->>Dev: Interaktive Navigation, Aufgabenerstellung, Fehlerbehebung anfordern
        Dev-->>Engine: Kognitive Belastung und Bewertung eintragen (Skala 1-5)
    end

    Runner-->>Dev: JSON-Ergebnisse in den Output-Ordner schreiben

    opt Systemvergleich (eigene Befehle)
        Dev->>Report: compare_systems.py auf gespeicherte Ergebnisse anwenden
        Dev->>DB: query_db.py für Feature-Matrix und Lücken aufrufen
        Report-->>Dev: Markdown-Synopse
    end
```

---

<a id="b-tests-beobachtung"></a><a id="b-tests"></a>
## 06. B-Tests: Beobachtungsbatterie (B001–B008)

B-Tests führen eine statische, automatisierte externe Beobachtung des Zielsystems durch, ohne fremden Code auszuführen:

| Test-ID | Name | Fokus | Prüfkriterium |
|---|---|---|---|
| **B001** | `file_inventory` | Dateipräsenz & Inventar | Zählt Dateien und Größen, gruppiert sie nach Kategorie, listet Einstiegsdateien wie `SKILL.md` und `README.md`. |
| **B002** | `format_consistency` | Formate & Kodierung | Prüft UTF-8-Lesbarkeit, Markdown-Überschriftenstil, Dateinamenstil und JSON-Einrückung. |
| **B003** | `directory_depth` | Strukturtiefe | Analysiert Ordnerhierarchien und warnt vor übermäßig verschachtelten Pfaden. |
| **B004** | `naming_analysis` | Namenskonventionen | Klassifiziert Namen (snake_case, kebab-case, PascalCase, ...) und bewertet die Einheitlichkeit. |
| **B005** | `documentation_check`| Dokumentationsabdeckung| Sucht `SKILL.md`, README und CHANGELOG, die README-Abdeckung der obersten Ordner und grundlegende SKILL-Abschnitte. |
| **B006** | `code_metrics` | Codemetriken & Dichte | Zählt Code-, Kommentar- und Leerzeilen je Sprache; listet die größten Dateien. |
| **B007** | `dependencies` | Abhängigkeitsprüfung | Listet Paketdateien, externe Python-/JS-Importe, URLs und fest verdrahtete Pfade. Lizenzen werden nicht bewertet. |
| **B008** | `age_analysis` | Zeitstempelanalyse | Wertet Änderungsdaten aus: jüngste Aktivität, älteste Dateien, Altersverteilung. |

---

<a id="o-tests-ausgabe"></a><a id="o-tests"></a>
## 07. O-Tests: Ausgabe- & Funktionsbatterie (O001–O008)

O-Tests prüfen, ob die Infrastruktur hinter den Ausgaben eines Systems vorhanden ist. **O001–O006 sind statisch**: Sie lesen Dateien und Metadaten und legen weder Aufgaben noch Gedächtniseinträge an, und sie stellen kein Backup wieder her. **O007 und O008 führen zusätzlich Code des Zielsystems aus**, wenn es einen Resolver nach dem bekannten CLI-Vertrag mitbringt. Richte sie deshalb nur auf Systeme, denen du vertraust.

| Test-ID | Name | Modus | Was geprüft wird |
|---|---|---|---|
| **O001** | `task_roundtrip` | statisch | Aufgabendatei existiert, hat eine erkennbare Struktur, ist beschreibbar und hat ein Archiv oder eine Historie. |
| **O002** | `memory_persistence` | statisch | Gedächtnisordner, Kurz- und Langzeitdateien mit Inhalt; eine Datenbank zählt als Bonus. |
| **O003** | `tool_registry` | statisch | Werkzeugordner, Werkzeugskripte, Werkzeugdokumentation, Registerdatei. |
| **O004** | `backup_restore` | statisch | Backup-Ordner und -Dateien, Papierkorb-Konvention, Backup-Dokumentation. Es wird nichts wiederhergestellt. |
| **O005** | `config_validation` | statisch | Konfigurationsdateien existieren und lassen sich parsen. |
| **O006** | `export_import` | statisch | Export- und Importordner, Exportskripte, Standardformate, Dokumentation. |
| **O007** | `module_findability` | statisch + live | Modulkatalog und Fähigkeitsangaben; ruft `resolve <id>` auf, wenn ein bekannter Resolver existiert. |
| **O008** | `stack_composition` | statisch + live | Stack-Katalog und Manifest-Verweise; ruft `resolve <manifest>` auf, wenn ein bekannter Composer existiert. |

Die Namen von O001–O006 sind historisch und benennen die Fähigkeit, nicht einen durchgeführten Roundtrip.

---

<a id="e-tests-erfahrung"></a><a id="e-tests"></a>
## 08. E-Tests: Erfahrungs- & UX-Batterie (E001–E010)

E-Tests evaluieren die qualitative kognitive Ergonomie und die Nutzbarkeit des Agenten-Workflows:

| Test-ID | Name | Evaluativer Schwerpunkt |
|---|---|---|
| **E001** | `skill_readability` | Verständlichkeit, Prägnanz und kognitiver Aufwand von `SKILL.md`. |
| **E002** | `navigation_ease` | Wie intuitiv ein Agent relevante Befehle und Pfade lokalisiert. |
| **E003** | `task_creation` | Reibungsarmut und Ergonomie beim Definieren neuer Aufgaben. |
| **E004** | `task_finding` | Treffsicherheit beim Filtern und Abfragen vorhandener Aufgabenstände. |
| **E005** | `memory_write` | Ergonomie beim Hinterlegen strukturierter und unstrukturierter Notizen. |
| **E006** | `memory_read` | Präzision beim semantischen oder stichwortbasierten Gedächtnisabruf. |
| **E007** | `tool_usage` | Fehlerhäufigkeit und Parameterreibung beim Aufrufen registrierter Tools. |
| **E008** | `error_recovery` | Resilienz bei fehlerhaften Skripten, fehlenden Dateien oder Fehleingaben. |
| **E009** | `session_startup` | Onboarding-Geschwindigkeit beim Start einer neuen Agentensitzung. |
| **E010** | `overall_impression`| Ganzheitliche subjektive Bewertung von Systemrobustheit und Ergonomie. |

---

<a id="bewertungsdimensionen"></a><a id="dimensions"></a>
## 09. 7 Bewertungsdimensionen & Notenskala

Die Ergebnisse werden über sieben Kerndimensionen auf einer Skala von 1,0 bis 5,0 synthetisiert:

| Dimension | Fragestellung | Zielzustand |
|---|---|---|
| **D1 Onboarding** | *Wie schnell kann ein neuer Agent produktiv arbeiten?* | Vollständig innerhalb von 1 Prompt; keine fehlenden Abhängigkeiten. |
| **D2 Navigation** | *Wie verlässlich findet der Agent Werkzeuge und Pfade?* | Vorhersehbare Pfade; strukturierte Ordner; konsistenter Index. |
| **D3 Gedächtnis** | *Wie dauerhaft und abfragbar ist der Sitzungszustand?* | Übersteht Neustarts; null Datenverlust; schneller Abruf. |
| **D4 Aufgaben** | *Wie robust ist das Task-Tracking und der Dispatch?* | Atomare Aktualisierungen; Idempotenz; klare Statusstände. |
| **D5 Kommunikation**| *Wie verständlich ist die Ausgabe- und Dialogführung?*| Sauberes Markdown; strukturierte Tabellen; klare Fehlerhinweise. |
| **D6 Werkzeuge** | *Wie nutzbar und zuverlässig sind die Tool-Schnittstellen?*| Valide Schemata; deterministische Exit-Codes; keine Abstürze. |
| **D7 Fehlertoleranz**| *Wie resilient reagiert das System auf Störungen?* | Fail-Closed; hilfreiche Vorschläge; Erhalt des Systemzustands. |

```
1.0: Sehr mangelhaft / Nicht vorhanden  ·  2.0: Mangelhaft  ·  3.0: Akzeptabel  ·  4.0: Gut  ·  5.0: Exzellent
```

---

<a id="ausfuehrungsprofile"></a><a id="profiles"></a>
## 10. Ausführungsprofile

**Automatisierte Profile** führen B- und O-Tests über die Kommandozeile aus:

| Profil | `run_external.py` | `test_runner.py` |
|---|---|---|
| **QUICK** | alle B-Tests | B001 + O001 |
| **STANDARD** (Vorgabe) | alle B- und O-Tests | B001–B005 + O001–O003 |
| **FULL** | alle B- und O-Tests, E-Tests als manuell vermerkt | alle B- und O-Tests |
| **OBSERVATION** | alle B-Tests | alle B-Tests |
| **OUTPUT** | alle O-Tests | alle O-Tests |
| **MODULE_STACK_FOCUS** | nicht verfügbar | O007 + O008 |

```bash
python system_diff_tests/testing/run_external.py "/pfad/zum/zielsystem" --profile OBSERVATION
python system_diff_tests/testing/test_runner.py "/pfad/zum/zielsystem" --profile MODULE_STACK_FOCUS
```

**Manuelle E-Test-Profile** sind Aufgabenlisten für ein LLM oder einen Menschen, als JSON in `system_diff_tests/testing/t_profiles/` hinterlegt. Einige heißen wie ein automatisiertes Profil, enthalten aber andere Tests:

| Profil | Geplante Zeit | E-Tests |
|---|---|---|
| **QUICK** | ~8 min | E001, E002, E010 |
| **STANDARD** | ~25 min | alle außer E008 |
| **MEMORY_FOCUS** | ~15 min | E005, E006, E010 |
| **TASK_FOCUS** | ~15 min | E003, E004, E010 |

---

<a id="feature-mapping-db"></a><a id="feature-db"></a>
## 11. Feature-Mapping-DB & Synopsis-Generator

Das Framework verfügt über eine integrierte SQLite-Datenbank (`system_diff_tests/mapping/`) mit **über 50 standardisierten Fähigkeitsdimensionen**:

- **Alias-Auflösung**: Vereinheitlicht systemspezifische Bezeichnungen (z. B. `tasks` vs. `todos` vs. `actions`).
- **Lückenanalyse**: Erkennt automatisch fehlende Funktionen im Vergleich konkurrierender Systeme.
- **Synopsis-Generator**: Vergleicht Systeme und generiert Markdown-Tabellen und JSON-Matrizen.

```bash
# Datenbank anlegen und füllen (54 Features, 7 Systeme), dann abfragen
python system_diff_tests/mapping/populate_db.py
python system_diff_tests/mapping/query_db.py matrix Memory
python system_diff_tests/mapping/query_db.py synopsis task_system
python system_diff_tests/mapping/query_db.py gaps recludOS
python system_diff_tests/mapping/query_db.py profile recludOS
```

Die mitgelieferten Daten beschreiben historische Systeme des Maintainers und dienen als Beispiel. Eigene Systeme trägst du in `populate_db.py` ein.

---

<a id="anwendungsfall-katalog"></a><a id="usecases"></a>
## 12. Anwendungsfall-Katalog (`usecases.json`)

Das Repository enthält einen maschinenlesbaren Katalog von **50 nutzerorientierten Anwendungsfällen** (`usecases.json`):
- Verfolgt den Abdeckungsstatus (`COVERED`, `PARTIAL`, `OPEN`) modularer Fähigkeiten.
- Momentaufnahme vom 2026-06-22, mit `tools/usecases_sync.py` aus einer BACH-Datenbank erzeugt; sie wird nicht automatisch aktualisiert.
- Zum Neuerzeugen ist eine lokale BACH-Installation nötig.

---

<a id="systemklassifikation"></a><a id="classification"></a>
## 13. Systemklassifikation

Vor der Durchführung von Tests wird das Zielsystem klassifiziert, um die passende Auswertung anzuwenden:

| Systemklasse | Definition | Testfokus |
|---|---|---|
| **SKILL** | Einzelfähigkeit in einer isolierten `SKILL.md` | Verständlichkeit der Anweisungen, Argumente, Schemakorrektheit |
| **AGENT / HUB** | Modulsammlung mit zentraler Steuerungslogik | Tool-Registrierung, Navigationsindex, Workflow-Ergonomie |
| **TEXT-OS** | Ganzheitliches LLM-Betriebssystem (BACH, recludOS) | Gesamter Lebenszyklus, Zustandspersistenz, Session-Recovery |

---

<a id="schnellstart"></a><a id="quickstart"></a>
## 14. Schnellstart & CLI-Befehlsreferenz

### Installation

```bash
# Repository klonen
git clone https://github.com/open201miles/201miles-tests.git
cd 201miles-tests

# Keine schweren externen Pakete erforderlich! Kern läuft auf Python 3.10+ Standard Library
```

### Mit deinem LLM installieren

```text
Installiere und verifiziere https://github.com/open201miles/201miles-tests (Release-Tag/Commit-Pin bevorzugen, keine ungeprüften curl|sh-Pipes):
1. Lies zuerst llms.txt und SKILL.md im Repo-Root.
2. Erstelle eine isolierte Umgebung (.venv) und führe den Installationsbefehl aus llms.txt aus (python -m pip install -e .).
3. Prüfe die Installation mit python -m unittest discover -s tests -p "test_*.py" sowie python tests/run_batteries.py --list und berichte das Ergebnis.
```

### Ausführen von Tests

```bash
# 1. Automatisierte statische Beobachtungstests ausführen (B-Tests)
python system_diff_tests/run_all.py "/pfad/zum/zielsystem" --only b

# 2. Automatisierte Prüfungen der Ausgabe-Infrastruktur ausführen (O-Tests)
python system_diff_tests/run_all.py "/pfad/zum/zielsystem" --only o

# 3. Vollständige automatisierte B- und O-Batterie ausführen
python system_diff_tests/run_all.py "/pfad/zum/zielsystem"

# 4. System-Alias aus system_diff_tests/config.py verwenden
#    (die mitgelieferten Aliase passen zur Ordnerstruktur des Maintainers; eigene dort ergänzen)
python system_diff_tests/run_all.py --system <alias>

# 5. Vordefinierte Checklisten-Batterien auflisten und starten
python tests/run_batteries.py --list
python tests/run_batteries.py --battery release_smoke --system-path "/pfad/zum/zielsystem"

# 6. Interne Regressionssuite des Repositories ausführen (46 automatisierte Tests)
python -m unittest discover -s tests -p "test_*.py"
pytest -ra
```

---

<a id="projektstruktur"></a><a id="structure"></a>
## 15. Projektstruktur & Modulaufbau

```
201miles-tests/
├── SKILL.md                         # LLM-orientierte Modulanweisungen & Grenzen
├── AGENTS.md                        # Agenten-Einstiegshinweise
├── ellmos-module.v2.json            # Kanonisches Modulmanifest (Schema v2)
├── ellmos-module.json               # Veraltetes v1-Manifest (Kompatibilitätsleser)
├── pyproject.toml                   # PEP 621/639 Paket-Metadaten, Ruff- & Pytest-Konfiguration
├── MANIFEST.in                      # Quellpaket-Packaging-Regeln
├── llms.txt                         # LLM-Kontext & Architekturindex
├── llm.txt                          # Kompatibilitätsverweis auf llms.txt
├── LICENSE                          # MIT-Lizenz
├── THIRD_PARTY_LICENSES.md          # SBOM, Apache-2.0-Helfer & 10 Invarianten
├── CODE_OF_CONDUCT.md               # Zweisprachiger Verhaltenskodex
├── CONTRIBUTING.md                  # Zweisprachige Beitragsrichtlinie & DCO
├── SECURITY.md                      # Sicherheitsrichtlinie & privater Meldeweg
├── usecases.json                    # 50 maschinenlesbare Anwendungsfälle
├── system_diff_tests/
│   ├── config.py                    # Zentrale Pfadkonfiguration und Systemauflösung
│   ├── run_all.py                   # Haupt-Runner für B- und O-Testbatterien
│   ├── testing_workflow.md          # Umfassende B/O/E-Methodik-Dokumentation
│   ├── comparation_workflow.md      # Methodik für systemübergreifende Vergleiche
│   ├── feature_mapping_workflow.md  # Dokumentation zur Feature-Mapping-Datenbank
│   ├── testing/
│   │   ├── run_external.py          # Kompatibilitätsrunner mit Profil-Engine
│   │   ├── b_tests/                 # B001–B008 Beobachtungstest-Implementierungen
│   │   ├── o_tests/                 # O001–O008 Prüfungen der Ausgabe-Infrastruktur
│   │   ├── e_tests/                 # E001–E010 Qualitative UX-Aufgaben
│   │   ├── playwright/              # Optionale Browser-Helfer (Apache-2.0)
│   │   ├── profiles/                # Vordefinierte Ausführungsprofile
│   │   └── t_profiles/              # Modulare Stack-Profile (MODULE_STACK_FOCUS)
│   └── mapping/
│       ├── schema.sql               # SQLite Feature-Mapping-Schema (50+ Dimensionen)
│       ├── populate_db.py           # Skript zur Initialisierung der Feature-DB
│       └── query_db.py              # Abfragewerkzeug und Diff-Generator
├── tests/
│   ├── test_metadata.py             # Vertragstests (PEP 621, URLs, Anker, Diagramme)
│   ├── test_documented_behaviour.py # Prüft die Dokumentation gegen den Code
│   ├── test_config_paths.py         # Pfadauflösungs-Regressionsprüfungen
│   ├── test_module_surfaces.py      # Manifest- und Profilpräsenztests
│   ├── test_public_readiness.py     # PII- und Datenschutz-Gate-Tests
│   ├── test_run_batteries.py        # Battery-Parser-Regressionsprüfungen
│   ├── test_module_stack_focus.py   # O007/O008 Wiring- und Register-Vertragstests
│   └── batteries/                   # Vordefinierte Checklisten-Batterien (.txt)
└── assets/
    ├── banner.png                   # Hochauflösendes Banner
    └── banner.svg                   # Vektor-SVG-Banner
```

---

<a id="oekosystem-integration"></a><a id="ecosystem"></a>
## 16. Ökosystem-Integration

`ellmos-tests` wurde aus dem Testkern von [BACH](https://github.com/ellmos-ai/bach) (heute das Altsystem *mile200*) herausgelöst und ist die gepflegte Quelle der B/O/E-Methode im Ökosystem [open201miles](https://github.com/open201miles). Python-Paket und Modul-ID heißen weiterhin `ellmos-tests`; das Repository heißt `201miles-tests`.

- **[BACH](https://github.com/ellmos-ai/bach)** ruft dieses Repository über einen Adapter auf (`bach test`), die Testlogik wird also nur an einer Stelle gepflegt.
- **[201miles-adaptive-installer](https://github.com/open201miles/201miles-adaptive-installer)** führt es in der Entwickler- und Diagnosestufe.
- **[system-explorer](https://github.com/open201miles/system-explorer)** kartiert, welche Komponente welche Funktion trägt. Nützlich, wenn die B-Tests zeigen, *dass* etwas fehlt, und du wissen willst, *was*.
- **[system-auditor](https://github.com/open201miles/system-auditor)** bündelt belegbasierte Audits über mehrere Rechner, während dieses Projekt jeweils einen Systemordner bewertet.
- **[project-docs-template](https://github.com/open201miles/project-docs-template)** liefert die Dokumentationsstruktur, deren Vorhandensein B005 prüft.

---

<a id="sicherheit-und-sla"></a><a id="security"></a>
## 17. Sicherheit

`ellmos-tests` läuft lokal mit deinen eigenen Benutzerrechten:

- **Keine erhöhten Rechte (`RunAsInvoker`)**: Administrator- oder Root-Rechte werden nicht angefordert.
- **Kein Netzwerkzugriff durch das Test-Harness**: Es überträgt weder Telemetrie noch Testdaten. Die optionalen Playwright-Helfer öffnen die Seiten, die du angibst.
- **Zielcode läuft ohne Sandbox**: O007 und O008 können ein Resolver-Skript des Zielsystems als Kindprozess mit 30 Sekunden Zeitlimit starten. Das ist keine Sandbox: Das Skript hat deine Benutzerrechte. Nutze `--only b` für Systeme, denen du nicht vertraust.
- **Meldungen**: Bitte über [GitHub Private Vulnerability Reporting](https://github.com/open201miles/201miles-tests/security/advisories/new). Reaktionszeiten sind Zielwerte ohne Zusage, siehe [SECURITY.md](SECURITY.md).

---

<a id="haftungsausschluss"></a><a id="liability"></a>
## 18. Gesetzlicher Hinweis & Haftungsausschluss

### Haftungsausschluss (§ 521 BGB, Schenkungs- bzw. Gefälligkeitsrecht)

Dieses Open-Source-Projekt wird unentgeltlich bereitgestellt. Soweit deutsches Recht gilt und die Überlassung als Schenkung einzuordnen ist, haftet der Schenker nach **§ 521 BGB** nur für **Vorsatz und grobe Fahrlässigkeit**; für Rechts- und Sachmängel gelten §§ 523, 524 BGB. Zwingende gesetzliche Haftung bleibt unberührt.

### Lizenz

Veröffentlicht unter den Bedingungen der **MIT-Lizenz**. Der vollständige Lizenztext befindet sich in [LICENSE](LICENSE). Die optionalen Playwright-Helfer sind von Apache-2.0-Code abgeleitet, siehe [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
Copyright © 2026 Lukas Geiger.
