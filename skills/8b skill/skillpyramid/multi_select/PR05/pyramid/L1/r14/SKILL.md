---
name: multi-select-pr05-r14
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determines applicable checks for supplier applications using attribute-based evaluation while maintaining task-specific logic for Check A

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
1. **Extract Attributes**: Identify the five public attributes from the application
2. **Determine Applicable Checks**:
   [reuse skill: attribute-based-check-applicability | when: attributes are available | provides: list of applicable checks]
3. **Inspect Required Checks**:
   - Always inspect Check A (Entity identity)
   - Inspect all checks returned from attribute-based-check-applicability
4. **Submit Report**: Include findings and evidence IDs for all applicable checks
   - Decide approve if all findings are consistent; otherwise, request_changes

## Verification
- Confirm checks are selected based on attribute combinations and the reused skill's output
- Ensure no checks are included that don't match defined conditions
- Verify Check A is always inspected regardless of applicability

## Constraints / Guardrails
- Only uses the five public attributes
- Follows the policy of at most two attribute dependencies per check
- Maintains task-specific logic for Check A
- Delegates applicability determination to the shared skill

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
