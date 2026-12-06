# Policy-as-Code & SARIF 2.1.0 Reporting

The `src/policy/` package enables CI guardrail enforcement, time-bounded audit waivers, baseline regression gating, and native GitHub Code Scanning SARIF output.

## Modules
- **`PolicyEngine`**: Registers declarative compliance rules and evaluates severity fail thresholds.
- **`SarifExporter`**: Formats findings into SARIF v2.1.0 JSON with stable `partialFingerprints`.
- **`SuppressionRegistry`**: Tracks justified waivers with automatic expiration checks.
- **`BaselineDiffGate`**: Differentiates net-new findings from legacy technical debt.
