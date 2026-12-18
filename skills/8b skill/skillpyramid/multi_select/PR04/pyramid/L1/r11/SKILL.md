---
name: multi-select-pr04-r11
description: |
  Supplier Application Check Applicability Rules (reused from check-applicability-attribute-rules)
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications by delegating to a shared attribute-based rule set.

## When to Use
- When evaluating check applicability for a supplier application
- When determining which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: evaluating check applicability | provides: attribute-based check rules]

## Verification
- Confirm attribute values match defined conditions
- Validate that only applicable checks are inspected
- Ensure findings align with attribute-based rules from the shared skill

## Constraints / Guardrails
- Each check depends on at most two attributes
- No attribute dependencies for Check A
- Rules are derived from observed rewards (1 = applies, 0 = does not apply)

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check
