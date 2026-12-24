# Security Policy

> **Response times:** This is a small open-source project. All response times named in this repository are goals, not commitments.
>
> **Antwortzeiten:** Dies ist ein kleines Open-Source-Projekt. Alle in diesem Repository genannten Antwortzeiten sind Ziele, keine Zusagen.

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 0.2.x   | :white_check_mark: |
| < 0.2   | :x: |

---

## Security Model and Execution Guarantees

`ellmos-tests` is designed with local-first, defensible isolation:

1. **Unprivileged User Mode (`RunAsInvoker`)**: The framework operates strictly under standard user privileges. It does not require or request administrator or root elevation.
2. **Zero-Egress Isolation**: Core test runners, observation engines, output validators, and SQLite feature databases operate completely offline. No telemetry, crash logs, or test data are transmitted to external endpoints.
3. **Target Sandboxing**: When executing target system CLI entrypoints or scripts during O-tests, operations are executed in isolated child processes with dedicated working directory parameters and timeout boundaries.
4. **Governance Invariants**: Adheres strictly to security and governance invariants `INV-LOCAL-01` through `INV-SLA-10` documented in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

---

## Reporting a Vulnerability

If you discover a security vulnerability in `ellmos-tests`, please report it responsibly:

1. **Do NOT disclose vulnerability details in a public issue.**
2. **Private Vulnerability Reporting status:** GitHub Private Vulnerability Reporting (`/security/advisories/new`) is currently disabled on this repository (`enabled: false`). Until it is enabled, open a minimal, detail-free `Security contact request` issue asking maintainer `@lukisch` to initiate a private disclosure channel — **never** include exploit code, reproduction payloads, secrets, or real user data in a public issue.
3. Once a private channel is open, include detailed information:
   - Impact and attack vector description
   - Minimal reproduction steps or proof-of-concept
   - Affected versions and environments

### Response Targets (Best Effort)

- **Initial Response**: Within **48 hours** (best-effort target, INV-SLA-10).
- **Status & Triage**: Within **5 business days** following initial response (best-effort target).
- **Fix & Disclosure**: Coordinated security release after validation and patch development.
