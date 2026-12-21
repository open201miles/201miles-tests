# Security Policy

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 0.2.x   | :white_check_mark: |
| < 0.2   | :x: |

---

## Security Model and Execution Guarantees

`ellmos-tests` runs locally with the rights of the calling user:

1. **Unprivileged User Mode (`RunAsInvoker`)**: The framework operates strictly under standard user privileges. It does not require or request administrator or root elevation.
2. **Zero-Egress Test Harness**: The runners, B- and O-tests, and SQLite feature databases open no network connections and send no telemetry. The optional Playwright helpers open the pages passed to them.
3. **Target Code Is Not Sandboxed**: B-tests and O001–O006 only read files. O007 and O008 may start a resolver script found in the target system as a child process with a 30-second timeout. The process runs with your user rights and can do whatever you can do, so run O-tests only against systems you trust, or restrict the run with `--only b`.
4. **Governance Invariants**: Adheres strictly to security and governance invariants `INV-LOCAL-01` through `INV-SLA-10` documented in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

---

## Reporting a Vulnerability

If you discover a security vulnerability in `ellmos-tests`, please report it responsibly:

1. **Do NOT disclose vulnerability details in a public issue.**
2. **Report privately** via GitHub Private Vulnerability Reporting: https://github.com/open201miles/201miles-tests/security/advisories/new
3. Please include:
   - Impact and attack vector description
   - Minimal reproduction steps or proof-of-concept
   - Affected versions and environments

### Response Targets (Best Effort)

- **Initial Response**: Within **48 hours** (best-effort target, INV-SLA-10).
- **Status & Triage**: Within **5 business days** following initial response (best-effort target).
- **Fix & Disclosure**: Coordinated security release after validation and patch development.
