---
name: multi-select-pr05-r15
description: |
  Supplier Application Check Applicability Rules with Reuse
---

## Purpose
Applies check applicability rules for supplier applications by delegating to a reusable attribute-based determination skill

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
1. **Determine Applicable Checks**:
   [reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: check applicability determination]
   - Delegates to the reusable skill to evaluate attribute-based conditions
   - Accepts all five public attributes as input

2. **Submit Report**:
   - Includes findings and evidence IDs from the reusable skill's inspection
   - Uses 'approve' if all findings are consistent, otherwise 'request_changes'

## Verification
- Confirms checks are selected based on attribute values from the reusable skill
- Ensures no task-specific logic is included

## Constraints / Guardrails
- Only uses the five public attributes
- Does not include task-specific logic
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs from the reusable skill
- Decision to approve or request changes based on findings
