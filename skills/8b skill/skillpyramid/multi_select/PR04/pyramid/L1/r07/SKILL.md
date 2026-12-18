---
name: multi-select-pr04-r07
description: |
  Supplier Application Check Applicability Rules (reused from check-applicability-attribute-rules)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks using attribute-based rules from the shared skill `check-applicability-attribute-rules`.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
1. [reuse skill: check-applicability-attribute-rules | when: attribute-based applicability | provides: check selection rules]
2. Submit report with findings from applicable checks and "approve" if findings are consistent.

## Verification
- Confirm attribute values match defined conditions in `check-applicability-attribute-rules`
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules

## Constraints / Guardrails
- Delegates to `check-applicability-attribute-rules` for all applicability logic
- No attribute dependencies for Check A (always applies)
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check
