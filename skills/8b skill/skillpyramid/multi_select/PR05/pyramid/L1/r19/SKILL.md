---
name: multi-select-pr05-r19
description: |
  Supplier Application Check Applicability Rules with attribute-based evaluation
---

# Supplier Application Check Applicability Rules

## Purpose
Determines applicable checks for supplier applications using attribute-based evaluation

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
1. [reuse skill: attribute-based-check-applicability | when: attribute evaluation needed | provides: check applicability]
2. Inspect checks based on the returned applicability results
3. Submit a report with all applicable checks, findings, and evidence IDs
4. Use `request_changes` if any findings are defective
5. Reserve one call for submission

## Verification
- Confirm checks are selected based on attribute values from the reusable skill
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Relies entirely on the attribute-based-check-applicability skill for attribute-based decisions
- Follows the policy of at most two attribute dependencies per check
- Does not include task-specific logic

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
