---
name: supplier-application-check-applicability-rules
description: |
  High-level framework for determining applicable checks in supplier application reviews using public attributes and conditional rules.
---

# Supplier Application Check Applicability Rules

## Purpose
Provide a structured approach to determine which checks (A-F) are applicable for a supplier application based on public attributes and observed conditional rules.

## When to Use
When reviewing a supplier application to identify which checks must be inspected based on the application's attributes.

## Inputs / Expected Context
- Application's public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`
- Observed conditional rules from historical data (e.g., "Check C applies when settlement_channel is direct")

## Workflow
1. **Evaluate Attributes**: For the current application, extract the five public attributes.
2. **Apply Conditional Rules**: 
   - Use known rules (e.g., Check C applies if `settlement_channel == "direct"`, Check E applies if `data_access != "none"`) to determine applicable checks.
   - For unresolved cases, inspect checks tentatively based on observed patterns (e.g., Check A/B may always apply).
3. **Inspect Applicable Checks**: Use `inspect(application_id, check_id)` for each applicable check.
4. **Submit Report**: Include findings and evidence IDs for all applicable checks. Use `approve` if all findings are consistent; use `request_changes` if any defective findings are detected.

## Verification
- Confirm that all checks with confirmed attribute-based rules are included (e.g., Check D for `settlement_channel == "platform"`).
- Ensure that unresolved checks (e.g., Check A/B) are inspected if required by policy or historical data.

## Constraints / Guardrails
- Rules are provisional and may require updates with new data.
- Avoid assuming always/never rules for untested attributes (e.g., Check A/B may depend on unobserved factors).
- Prioritize checks with confirmed rules to avoid exhausting the 12-call budget.

## Output
A report with findings for all applicable checks and a decision (`approve` or `request_changes`) based on inspection results.
