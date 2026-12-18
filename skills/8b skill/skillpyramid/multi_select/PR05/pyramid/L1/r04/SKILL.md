---
name: multi-select-pr05-r04
description: |
  Supplier Application Review Rules with Attribute-based Check Applicability
---

## Purpose
Selects applicable checks for supplier applications based on attribute values using the attribute-based-check-applicability skill.

## When to Use
- When evaluating check requirements for a supplier application
- When determining which checks to inspect based on attribute combinations

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Evaluate Applicability**: Use the attribute-based-check-applicability skill to evaluate which checks are applicable based on the five attributes.
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use approve if all applicable checks pass; otherwise, request changes.

## Verification
- Confirm checks are selected based on attribute values using the attribute-based-check-applicability skill.

## Constraints / Guardrails
- Only uses the five public attributes
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings

[reuse skill: attribute-based-check-applicability | when: attribute-based applicability | provides: check applicability determination]
