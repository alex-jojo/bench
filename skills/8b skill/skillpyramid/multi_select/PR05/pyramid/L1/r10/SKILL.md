---
name: determine-check-applicability
description: |
  Reusable capability to determine which checks are applicable based on supplier application attributes
---

# Determine Check Applicability

## Purpose
Selects applicable checks for supplier applications based on attribute values by reusing attribute-based evaluation logic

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
2. **[reuse skill: attribute-based-check-applicability | when: attributes extracted | provides: applicable checks]**
3. **Compile Results**: Aggregate findings from the attribute-based evaluation
4. **Submit Report**: Include findings and evidence IDs for all applicable checks

## Verification
- Confirm checks are selected based on attribute values through delegated evaluation
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Delegates attribute evaluation to specialized skill
- Only uses the five public attributes
- Follows the policy of at most two attribute dependencies per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
