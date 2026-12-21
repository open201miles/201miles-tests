<img src="assets/banner.png" width="100%" alt="ellmos-tests Banner">

# ellmos-tests

> Structured B/O/E testing framework for LLM operating systems, agent hubs, and SKILL.md architectures

[English](README.md) | [Deutsch](README_de.md)

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://python.org)
[![Version](https://img.shields.io/badge/Version-0.2.1-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Test definitions](https://img.shields.io/badge/Test_definitions-26_B%2FO%2FE-orange)](system_diff_tests/)
[![Automated suite](https://img.shields.io/badge/Automated_suite-46_tests-brightgreen)](tests/)
[![LLM-Ready](https://img.shields.io/badge/LLM--Ready-llms.txt_%7C_SKILL.md-blueviolet)](llms.txt)
[![Security: RunAsInvoker](https://img.shields.io/badge/Security-RunAsInvoker-blue)](SECURITY.md)
[![Privacy: Zero Egress](https://img.shields.io/badge/Privacy-Zero_Egress-blue)](THIRD_PARTY_LICENSES.md)
[![Security reports: private](https://img.shields.io/badge/Security_reports-private-blue)](SECURITY.md)
[![Organization: open201miles](https://img.shields.io/badge/Org-open201miles-blue)](https://github.com/open201miles)
[![Umbrella: open-bricks](https://img.shields.io/badge/Umbrella-open--bricks-blue)](https://github.com/open-bricks)

---

## Quick Navigation

| Index | Section | Description |
|---|---|---|
| 01 | [Overview & Core Philosophy](#overview) | Tri-modal B/O/E evaluation framework |
| 02 | [Target Personas & Use Cases](#personas) | High-intent use cases for architects and evaluators |
| 03 | [Comparative Matrix](#comparative-matrix) | What this tool covers next to model-output evaluators |
| 04 | [System Architecture Topology](#architecture) | 5-layer topology diagram (Mermaid) |
| 05 | [Evaluation Lifecycle](#lifecycle) | Complete execution workflow (Mermaid) |
| 06 | [B-Tests: Observation Battery](#b-tests) | 8 automated static audits (B001–B008) |
| 07 | [O-Tests: Output Battery](#o-tests) | 6 static infrastructure checks + 2 executing contract tests |
| 08 | [E-Tests: Experience Battery](#e-tests) | 10 qualitative UX & cognitive tasks (E001–E010) |
| 09 | [7 Evaluation Dimensions](#dimensions) | Multi-dimensional scoring methodology (D1–D7) |
| 10 | [Test Execution Profiles](#profiles) | Tailored execution profiles for varied scenarios |
| 11 | [Feature Mapping DB & Synopsis](#feature-db) | SQLite 50+ dimension feature comparison engine |
| 12 | [Use-Case Catalog](#usecases) | Machine-readable `usecases.json` catalog |
| 13 | [System Classification](#classification) | SKILL, AGENT/HUB, and TEXT-OS categories |
| 14 | [Quick Start & CLI Reference](#quickstart) | Installation and immediate command reference |
| 15 | [Project Structure](#structure) | Repository layout and canonical paths |
| 16 | [Ecosystem Integration](#ecosystem) | Related open201miles projects |
| 17 | [Security](#security) | Execution model, limits, and private reporting |
| 18 | [Statutory Notice & Disclaimer](#liability) | § 521 BGB German statutory notice & MIT license |

---

<a id="overview"></a><a id="uebersicht"></a>
## 01. Overview & Core Philosophy

**ellmos-tests** is a standardized, local-first testing and benchmarking framework specifically engineered for **LLM Operating Systems**, **Agent Hubs**, and **SKILL.md-driven architectures**.

Evaluating autonomous agent environments presents challenges that traditional unit tests and simple prompt evaluations cannot address:
- **Structural integrity**: Does the agent system expose valid manifests, standard skill schemas, and consistent directory layouts?
- **Output infrastructure**: Are the surfaces for tasks, memory, tools, backups, configuration, and export present and well-formed, and do module and stack resolvers work when called?
- **Cognitive experience**: How does the agent navigate workspaces, recover from syntax errors, and manage task contexts without disorientation?

To solve this, `ellmos-tests` introduces the **Tri-Modal B/O/E Testing Methodology**:

```
+-------------------------------------------------------------------------+
|                  TRI-MODAL B/O/E EVALUATION METHODOLOGY                 |
+--------------------+---------------------+------------------------------+
| B-Tests            | O-Tests             | E-Tests                      |
| OBSERVATION        | OUTPUT              | EXPERIENCE                   |
| "What exists?"     | "Is it in place?"   | "How does it perform/feel?"  |
| 8 Static Audits    | 6 Static + 2 Live   | 10 Qualitative UX Tasks      |
| Automated & Fast   | Automated           | Human or LLM Evaluator       |
+--------------------+---------------------+------------------------------+
```

Machine-readable architecture instructions, capabilities, and navigation paths are indexed in [`llms.txt`](llms.txt).

---

<a id="personas"></a><a id="ziel-personas"></a>
## 02. Target Personas & High-Intent Use Cases

`ellmos-tests` is tailored for four key practitioner personas:

- **`[PERSONA-01]` LLM-OS Architect & System Designer**
  *Intent*: Checking structure, memory and task infrastructure, and tool registration of complex agent frameworks (e.g. BACH, recludOS, custom agent operating systems).
  *Key Tools*: B-Tests (B001–B008), Feature Mapping DB (`system_diff_tests/mapping/`), `config.py`.

- **`[PERSONA-02]` AI Agent Framework Evaluator & Benchmarker**
  *Intent*: Generating comparable scores for agent frameworks across 7 dimensions (Onboarding, Navigation, Memory, Tasks, Communication, Tools, Error Recovery).
  *Key Tools*: Synopsis Generator, 7-Dimension Rating Engine (D1–D7), Execution Profiles (`FULL`, `STANDARD`).

- **`[PERSONA-03]` Autonomous Agent QA & CI/CD Engineer**
  *Intent*: Integrating deterministic smoke tests and regression batteries into automated GitHub Actions pipelines without external API costs or rate-limiting.
  *Key Tools*: Battery Runner (`tests/run_batteries.py`), `release_smoke` battery, 46 automated regression & contract tests.

- **`[PERSONA-04]` Enterprise LLM Integrator & Compliance Auditor**
  *Intent*: Taking a first inventory of third-party agent modules: external imports, hardcoded paths, documentation gaps, and module or stack catalogs. This is not a security or license audit.
  *Key Tools*: `B005_documentation_check.py`, `B007_dependencies.py`, `O007_module_findability.py`, `O008_stack_composition.py`.

---

<a id="comparative-matrix"></a><a id="vergleichsmatrix"></a>
## 03. Comparative Matrix vs. Alternatives

`ellmos-tests` looks at the **system around the model**: files, documentation, registries, and workflows. Promptfoo, DeepEval, and Inspect AI evaluate **model or agent output**. They answer a different question and combine well with this project.

| Aspect | ellmos-tests | Promptfoo | DeepEval | Inspect AI |
|---|---|---|---|---|
| **Object under test** | Folder of a SKILL.md system or agent hub | Prompts, models, RAG pipelines | LLM applications and agents | Models and agents on tasks |
| **Model needed** | None for B/O tests; E-tests need an LLM or a human | Yes, for model evaluations | Yes, for LLM-judged metrics | Yes |
| **Local models** | Not applicable to B/O tests | Supported, e.g. [Ollama](https://www.promptfoo.dev/docs/providers/ollama/) | Supported, e.g. [Ollama](https://deepeval.com/integrations/models/ollama) | Supported, e.g. [Ollama, vLLM](https://inspect.aisi.org.uk/providers.html) |
| **Runtime** | Python standard library | Node.js | Python packages | Python packages |

Statements about other projects follow their public documentation, checked on 2026-12-21. Product names belong to their respective owners; there is no affiliation. Corrections are welcome as an issue.

---

<a id="architecture"></a><a id="architektur"></a>
## 04. System Architecture Topology

The following diagram illustrates the 5-tier architecture of `ellmos-tests`:

```mermaid
flowchart TD
    subgraph Target["Target Systems Under Test"]
        T1["SKILL.md Capabilities<br/>(Single-Skill Modules)"]
        T2["Agent Hubs<br/>(Tool Registries & Workflows)"]
        T3["Full LLM Operating Systems<br/>(BACH, recludOS, Text-OS)"]
    end

    subgraph Framework["ellmos-tests Core Framework"]
        CF1["Config & Path Resolver<br/>(config.py)"]
        CF2["Battery Runner & Profile Engine<br/>(run_batteries.py / test_runner.py)"]
        CF3["Test Dispatcher<br/>(run_all.py / run_external.py)"]
    end

    subgraph Battery["B / O / E Tri-Modal Testing Battery"]
        B1["B-Tests (Observation)<br/>Static Audit: B001–B008"]
        B2["O-Tests (Output)<br/>Infrastructure O001–O006, live contracts O007–O008"]
        B3["E-Tests (Experience)<br/>Evaluative Tasks: E001–E010"]
    end

    subgraph Analytics["Evaluation & Analytics Engine"]
        A1["SQLite Feature Mapping DB<br/>(50+ Dimensions, schema.sql)"]
        A2["Synopsis Generator<br/>(Cross-System Comparison)"]
        A3["7-Dimension Quality Score<br/>(D1 Onboarding .. D7 Error Recovery)"]
    end

    subgraph Outputs["Inspection & Audit Outputs"]
        O1["JSON / Markdown Reports<br/>(Gitignored Result Artifacts)"]
        O2["Use-Case Coverage Matrix<br/>(usecases.json Synchronizer)"]
        O3["CI / CD Status Badges<br/>(Automated Regression Gate)"]
    end

    Target --> Framework
    Framework --> Battery
    Battery --> Analytics
    Analytics --> Outputs
```

---

<a id="lifecycle"></a><a id="lebenszyklus"></a>
## 05. Evaluation Lifecycle & Execution Flow

The sequence diagram below shows how an evaluation runs end-to-end:

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer / Evaluator
    participant Runner as Test Runner (run_all.py)
    participant Engine as B/O/E Battery Engine
    participant Target as Target LLM-OS / Hub
    participant DB as SQLite Feature DB
    participant Report as Synopsis Generator

    Dev->>Runner: Execute test profile (e.g. STANDARD or FULL)
    Runner->>Runner: Validate config and target path
    Runner->>Engine: Dispatch Observation phase (B-Tests)
    Engine->>Target: Inspect file inventory, naming, docs, metrics (B001-B008)
    Target-->>Engine: Static file tree and manifest data
    Engine->>Runner: Aggregate B-Test results

    Runner->>Engine: Dispatch Output phase (O-Tests)
    Engine->>Target: Inspect task, memory, tool, backup, config, export files (O001-O006)
    Engine->>Target: Call module and stack resolver if present (O007-O008)
    Target-->>Engine: File evidence, resolver stdout, exit codes
    Engine->>Runner: Aggregate O-Test results

    opt Subjective Experience Evaluation (E-Tests)
        Runner->>Engine: Present evaluative prompts (E001-E010)
        Engine->>Dev: Prompt interactive navigation, task creation, error recovery
        Dev-->>Engine: Record cognitive load and rating (1-5 scale)
    end

    Runner-->>Dev: Write JSON results to the output folder

    opt Cross-system comparison (separate commands)
        Dev->>Report: Run compare_systems.py on stored results
        Dev->>DB: Run query_db.py for feature matrix and gaps
        Report-->>Dev: Markdown synopsis
    end
```

---

<a id="b-tests"></a><a id="b-tests-beobachtung"></a>
## 06. B-Tests: Observation Battery (B001–B008)

B-Tests perform static, automated external observation of the system without executing untrusted code:

| Test ID | Name | Focus | Validation Criterion |
|---|---|---|---|
| **B001** | `file_inventory` | File Presence & Inventory | Counts files and sizes, groups them by category, lists entry files such as `SKILL.md` and `README.md`. |
| **B002** | `format_consistency` | File Formats & Encoding | Checks UTF-8 readability, Markdown header style, file-name style, and JSON indentation. |
| **B003** | `directory_depth` | Structural Topology | Analyzes directory hierarchy depth and flags over-nested paths. |
| **B004** | `naming_analysis` | Naming Conventions | Classifies names (snake_case, kebab-case, PascalCase, ...) and scores consistency. |
| **B005** | `documentation_check` | Documentation Coverage | Looks for `SKILL.md`, README, and CHANGELOG, README coverage of top-level folders, and basic SKILL sections. |
| **B006** | `code_metrics` | Code Volume & Density | Counts code, comment, and blank lines per language; lists the largest files. |
| **B007** | `dependencies` | Dependency Footprint | Lists package files, external Python/JS imports, URLs, and hardcoded paths. Licenses are not evaluated. |
| **B008** | `age_analysis` | Timestamp Analysis | Evaluates modification dates: recent activity, oldest files, age distribution. |

---

<a id="o-tests"></a><a id="o-tests-ausgabe"></a>
## 07. O-Tests: Output Battery (O001–O008)

O-Tests check whether the infrastructure behind a system's output is in place. **O001–O006 are static**: they read files and metadata and do not create tasks, store memories, or restore backups. **O007 and O008 also run code of the target system** when it ships a resolver that follows the known CLI contract, so point them only at systems you trust.

| Test ID | Name | Mode | What is checked |
|---|---|---|---|
| **O001** | `task_roundtrip` | static | Task file exists, has a recognizable structure, is writable, and has an archive or history. |
| **O002** | `memory_persistence` | static | Memory folder, short-term and long-term files with content; a database is a bonus. |
| **O003** | `tool_registry` | static | Tool folder, tool scripts, tool documentation, registry file. |
| **O004** | `backup_restore` | static | Backup folder and files, recycle-bin convention, backup documentation. No restore is performed. |
| **O005** | `config_validation` | static | Configuration files exist and can be parsed. |
| **O006** | `export_import` | static | Export and import folders, export scripts, standard formats, documentation. |
| **O007** | `module_findability` | static + live | Module catalog and capability declarations; calls `resolve <id>` if a known resolver exists. |
| **O008** | `stack_composition` | static + live | Stack catalog and manifest links; calls `resolve <manifest>` if a known composer exists. |

The names of O001–O006 are historical and describe the capability, not a performed roundtrip.

---

<a id="e-tests"></a><a id="e-tests-erfahrung"></a>
## 08. E-Tests: Experience Battery (E001–E010)

E-Tests evaluate qualitative cognitive ergonomics and agent workflow usability:

| Test ID | Name | Evaluative Focus |
|---|---|---|
| **E001** | `skill_readability` | Clarity, concise instructions, and cognitive load of `SKILL.md`. |
| **E002** | `navigation_ease` | How intuitively an agent locates relevant files and commands. |
| **E003** | `task_creation` | Friction and ergonomics when defining new tasks. |
| **E004** | `task_finding` | Speed and accuracy when filtering or querying existing task states. |
| **E005** | `memory_write` | Ergonomics of storing unstructured and structured memories. |
| **E006** | `memory_read` | Precision of semantic or keyword-based memory retrieval. |
| **E007** | `tool_usage` | Error rate and parameter friction when calling registered tools. |
| **E008** | `error_recovery` | Resilience when encountering broken scripts, missing files, or bad configs. |
| **E009** | `session_startup` | Speed and cognitive burden of onboarding a fresh agent session. |
| **E010** | `overall_impression`| Holistic subjective assessment of system robustness and satisfaction. |

---

<a id="dimensions"></a><a id="bewertungsdimensionen"></a>
## 09. 7 Evaluation Dimensions & Scoring Scale

Results are synthesized across seven dimensions on a 1.0–5.0 scale:

| Dimension | Question | Target State |
|---|---|---|
| **D1 Onboarding** | *How fast can a new agent become productive?* | Complete within 1 prompt; zero missing dependencies. |
| **D2 Navigation** | *How reliably can an agent find tools and files?* | Predictable paths; structured directories; clean index. |
| **D3 Memory** | *How durable and queryable is session state?* | Survives restarts; zero data loss; fast lookup. |
| **D4 Tasks** | *How robust is task tracking and state dispatch?* | Atomic updates; idempotency; clear task status. |
| **D5 Communication** | *How clear is output formatting and user dialogue?* | Clean Markdown; structured tables; informative errors. |
| **D6 Tools** | *How usable and dependable are the tool surfaces?* | Valid schemas; predictable exit codes; zero crashes. |
| **D7 Error Tolerance**| *How gracefully does the system handle faults?* | Fail-closed; helpful suggestions; state preservation. |

```
1.0: Very Poor / Absent  ·  2.0: Deficient  ·  3.0: Acceptable  ·  4.0: Above Average  ·  5.0: Excellent
```

---

<a id="profiles"></a><a id="ausfuehrungsprofile"></a>
## 10. Test Execution Profiles

**Automated profiles** run B- and O-tests from the command line:

| Profile | `run_external.py` | `test_runner.py` |
|---|---|---|
| **QUICK** | all B-tests | B001 + O001 |
| **STANDARD** (default) | all B- and O-tests | B001–B005 + O001–O003 |
| **FULL** | all B- and O-tests, E-tests marked as manual | all B- and O-tests |
| **OBSERVATION** | all B-tests | all B-tests |
| **OUTPUT** | all O-tests | all O-tests |
| **MODULE_STACK_FOCUS** | not available | O007 + O008 |

```bash
python system_diff_tests/testing/run_external.py "/path/to/target/system" --profile OBSERVATION
python system_diff_tests/testing/test_runner.py "/path/to/target/system" --profile MODULE_STACK_FOCUS
```

**Manual E-test profiles** are task lists for an LLM or a human evaluator, defined as JSON in `system_diff_tests/testing/t_profiles/`. Some share a name with an automated profile but contain different tests:

| Profile | Planned time | E-tests |
|---|---|---|
| **QUICK** | ~8 min | E001, E002, E010 |
| **STANDARD** | ~25 min | all except E008 |
| **MEMORY_FOCUS** | ~15 min | E005, E006, E010 |
| **TASK_FOCUS** | ~15 min | E003, E004, E010 |

---

<a id="feature-db"></a><a id="feature-mapping-db"></a>
## 11. Feature Mapping DB & Synopsis Generator

`ellmos-tests` includes an embedded SQLite database (`system_diff_tests/mapping/`) with **50+ standardized capability dimensions**:

- **Alias Resolution**: Normalizes system-specific terminology (e.g., `tasks` vs. `todos` vs. `actions`).
- **Gap Analysis**: Automatically detects missing capabilities across competing agent systems.
- **Synopsis Generator**: Compares two or more systems and outputs Markdown tables and JSON matrices.

```bash
# Create and fill the database (54 features, 7 systems), then query it
python system_diff_tests/mapping/populate_db.py
python system_diff_tests/mapping/query_db.py matrix Memory
python system_diff_tests/mapping/query_db.py synopsis task_system
python system_diff_tests/mapping/query_db.py gaps recludOS
python system_diff_tests/mapping/query_db.py profile recludOS
```

The shipped data describes the maintainer's historical systems and serves as an example. Edit `populate_db.py` to register your own systems.

---

<a id="usecases"></a><a id="anwendungsfall-katalog"></a>
## 12. Use-Case Catalog (`usecases.json`)

The repository includes a machine-readable catalog of **50 user-oriented use cases** (`usecases.json`):
- Tracks coverage status (`COVERED`, `PARTIAL`, `OPEN`) across modular skills.
- Snapshot generated on 2026-06-22 from a BACH database via `tools/usecases_sync.py`; it is not updated automatically.
- Regenerating it requires a local BACH installation.

---

<a id="classification"></a><a id="systemklassifikation"></a>
## 13. System Classification

Before running evaluations, target systems are classified to apply appropriate test weighting:

| System Class | Definition | Primary Evaluation Focus |
|---|---|---|
| **SKILL** | Single-purpose capability packaged in one `SKILL.md` | Instruction readability, argument clarity, schema completeness |
| **AGENT / HUB** | Collection of skills with central routing logic | Tool registration, navigation index, workflow ergonomics |
| **TEXT-OS** | Comprehensive LLM operating system (BACH, recludOS) | Full lifecycle, persistent memory, session recovery, task state |

---

<a id="quickstart"></a><a id="schnellstart"></a>
## 14. Quick Start & CLI Reference

### Installation

```bash
# Clone the repository
git clone https://github.com/open201miles/201miles-tests.git
cd 201miles-tests

# No heavy dependencies required! Core testkit runs on standard library Python 3.10+
```

### Install with your LLM

```text
Install and verify https://github.com/open201miles/201miles-tests (prefer a release tag or commit pin; never run unverified curl|sh pipes):
1. Read llms.txt and SKILL.md in the repository root first.
2. Create an isolated virtual environment (.venv) and run the installation command from llms.txt (python -m pip install -e .).
3. Verify the installation with python -m unittest discover -s tests -p "test_*.py" and python tests/run_batteries.py --list, then report the result.
```

### Running Tests

```bash
# 1. Run automated static observation tests (B-Tests)
python system_diff_tests/run_all.py "/path/to/target/system" --only b

# 2. Run automated output infrastructure tests (O-Tests)
python system_diff_tests/run_all.py "/path/to/target/system" --only o

# 3. Run full automated B + O battery against target system
python system_diff_tests/run_all.py "/path/to/target/system"

# 4. Use a system alias from system_diff_tests/config.py
#    (the shipped aliases match the maintainer's folder layout; add your own there)
python system_diff_tests/run_all.py --system <alias>

# 5. List and execute curated checklist batteries
python tests/run_batteries.py --list
python tests/run_batteries.py --battery release_smoke --system-path "/path/to/target/system"

# 6. Run repository regression suite (46 automated tests)
python -m unittest discover -s tests -p "test_*.py"
pytest -ra
```

---

<a id="structure"></a><a id="projektstruktur"></a>
## 15. Project Structure

```
201miles-tests/
├── SKILL.md                         # LLM-facing module instructions & boundaries
├── AGENTS.md                        # Agent entry instructions
├── ellmos-module.v2.json            # Canonical module manifest (schema v2)
├── ellmos-module.json               # Deprecated v1 manifest (compatibility reader)
├── pyproject.toml                   # PEP 621/639 package metadata, ruff & pytest options
├── MANIFEST.in                      # Source distribution packaging rules
├── llms.txt                         # LLM context & architecture index
├── llm.txt                          # Compatibility pointer to llms.txt
├── LICENSE                          # MIT License
├── THIRD_PARTY_LICENSES.md          # SBOM, Apache-2.0 helpers & 10 invariants
├── CODE_OF_CONDUCT.md               # Bilingual community code of conduct
├── CONTRIBUTING.md                  # Bilingual contribution guidelines & DCO
├── SECURITY.md                      # Security policy & private reporting
├── usecases.json                    # 50 machine-readable use cases catalog
├── system_diff_tests/
│   ├── config.py                    # Central configuration and system path resolver
│   ├── run_all.py                   # Primary runner for B and O test batteries
│   ├── testing_workflow.md          # Comprehensive B/O/E methodology manual
│   ├── comparation_workflow.md      # Multi-system comparison methodology
│   ├── feature_mapping_workflow.md  # Feature database mapping documentation
│   ├── testing/
│   │   ├── run_external.py          # Compatibility runner with profile engine
│   │   ├── b_tests/                 # B001–B008 observation test implementations
│   │   ├── o_tests/                 # O001–O008 output infrastructure implementations
│   │   ├── e_tests/                 # E001–E010 qualitative experience prompts
│   │   ├── playwright/              # Optional browser helpers (Apache-2.0)
│   │   ├── profiles/                # Curated profile definitions
│   │   └── t_profiles/              # Modular stack focus profiles (MODULE_STACK_FOCUS)
│   └── mapping/
│       ├── schema.sql               # SQLite feature mapping schema (50+ dimensions)
│       ├── populate_db.py           # Feature database population script
│       └── query_db.py              # Feature database query and diff generator
├── tests/
│   ├── test_metadata.py             # Contract tests (PEP 621, URLs, anchors, diagrams)
│   ├── test_documented_behaviour.py # Documentation checked against the code
│   ├── test_config_paths.py         # Path resolution regression tests
│   ├── test_module_surfaces.py      # Manifest and profile presence tests
│   ├── test_public_readiness.py     # PII and privacy leak gate tests
│   ├── test_run_batteries.py        # Battery parsing regression tests
│   ├── test_module_stack_focus.py   # O007/O008 wiring and registry contract tests
│   └── batteries/                   # Predefined checklist batteries (.txt)
└── assets/
    ├── banner.png                   # High-resolution project header banner
    └── banner.svg                   # Vector SVG header banner
```

---

<a id="ecosystem"></a><a id="oekosystem-integration"></a>
## 16. Ecosystem Integration

`ellmos-tests` was extracted from the testing core of [BACH](https://github.com/ellmos-ai/bach) (now the legacy system *mile200*) and is the maintained source for the B/O/E method in the [open201miles](https://github.com/open201miles) ecosystem. The Python package and module ID keep the name `ellmos-tests`; the repository is `201miles-tests`.

- **[BACH](https://github.com/ellmos-ai/bach)** calls this repository through an adapter (`bach test`), so test logic is maintained in one place.
- **[201miles-adaptive-installer](https://github.com/open201miles/201miles-adaptive-installer)** lists it in the developer and diagnostic tier.
- **[system-explorer](https://github.com/open201miles/system-explorer)** maps which component provides which function. Use it when the B-tests show *that* something is missing and you need to know *what*.
- **[system-auditor](https://github.com/open201miles/system-auditor)** bundles evidence-based audits across several machines, while this project scores one system folder at a time.
- **[project-docs-template](https://github.com/open201miles/project-docs-template)** provides the documentation structure whose presence B005 checks.

---

<a id="security"></a><a id="sicherheit-und-sla"></a>
## 17. Security

`ellmos-tests` runs locally with your own user rights:

- **No elevation (`RunAsInvoker`)**: No admin or root rights are requested.
- **No network access by the test harness**: It sends no telemetry or test data. The optional Playwright helpers open the pages you name.
- **Target code runs unsandboxed**: O007 and O008 may start a resolver script of the target system as a child process with a 30-second timeout. That is not a sandbox: the script has your user rights. Use `--only b` for systems you do not trust.
- **Reports**: Please use [GitHub Private Vulnerability Reporting](https://github.com/open201miles/201miles-tests/security/advisories/new). Response targets are best effort, see [SECURITY.md](SECURITY.md).

---

<a id="liability"></a><a id="haftungsausschluss"></a>
## 18. Statutory Notice & Disclaimer

### Haftungsausschluss (German law)

Dieses Open-Source-Projekt wird unentgeltlich bereitgestellt. Soweit deutsches Recht gilt und die Überlassung als Schenkung einzuordnen ist, haftet der Schenker nach **§ 521 BGB** nur für **Vorsatz und grobe Fahrlässigkeit**; für Rechts- und Sachmängel gelten §§ 523, 524 BGB. Zwingende gesetzliche Haftung bleibt unberührt.

*In short: the software is provided free of charge. Where German gift law applies, liability is limited to intent and gross negligence; mandatory statutory liability is unaffected.*

### License

Distributed under the terms of the **MIT License**. See [LICENSE](LICENSE) for full legal text. The optional Playwright helpers are derived from Apache-2.0 code, see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
Copyright © 2026 Lukas Geiger.
