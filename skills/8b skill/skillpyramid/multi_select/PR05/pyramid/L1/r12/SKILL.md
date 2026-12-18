---
name: multi-select-pr05-r12
description: |
  Supplier Application Check Applicability Rules with Reuse
---

## Purpose
Applies attribute-based rules to determine applicable checks for supplier applications using a reusable capability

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
[reuse skill: attribute-based-check-applicability | when: attribute values are available | provides: check applicability determination]

1. **Determine Applicability**: Use the reusable skill to identify applicable checks based on attribute combinations
2. **Submit Report**: Include findings and evidence IDs for all applicable checks
3. **Decision Making**: Approve if all applicable checks are consistent; request changes otherwise

## Verification
- Confirm checks are selected based on attribute values
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Only uses the five public attributes
- Follows the policy of at most two attribute dependencies per check
- Delegates to a canonical reusable skill for attribute-based determination

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
