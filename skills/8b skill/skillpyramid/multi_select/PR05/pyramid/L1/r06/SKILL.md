---
name: multi-select-pr05-r06
description: |
  Supplier Application Check Applicability Rules with Reused Logic
---

## Purpose
Determines applicable checks for supplier applications using attribute-based rules and reusable logic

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
1. **Evaluate Attributes**: Extract the five public attributes from the application
2. **Determine Applicable Checks**:
   [reuse skill: attribute-based-check-applicability | when: attributes are available | provides: attribute-based check selection]
3. **Add Always Applicable Checks**:
   - Always inspect Check A (Entity Identity) and Check B (Account Ownership) regardless of attributes
4. **Submit Report**: Include findings and evidence IDs for all applicable checks
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`

## Verification
- Confirm attribute-based checks are selected using the reusable skill
- Ensure always applicable checks (A and B) are included regardless of attributes

## Constraints / Guardrails
- Only uses the five public attributes for conditional checks
- Separates always applicable checks from attribute-dependent logic
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
