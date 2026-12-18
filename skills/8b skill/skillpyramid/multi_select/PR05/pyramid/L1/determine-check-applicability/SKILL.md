---
name: check-applicability-by-attributes
description: |
  Evaluates check applicability using attribute combinations
---

# Check Applicability by Attributes

## Purpose
Determines which checks are applicable based on combinations of supplier attributes

## When to Use
- When assessing check requirements for a supplier application
- When evaluating applicability using policy-defined attribute relationships

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Extract Attributes**: Identify the five public attributes from the application
2. **Evaluate Conditions**:
   - Check A: data_access == "none"
   - Check B: supplier_tier == "premium"
   - Check C: settlement_channel == "direct"
   - Check D: settlement_channel == "platform"
   - Check E: data_access == "personal"
   - Check F: onsite_service == true
3. **Select Applicable Checks**: Compile list of checks matching any condition

## Verification
- Confirm checks are selected based on attribute values
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Only uses the five public attributes
- Follows policy of at most two attribute dependencies per check
- Does not include task-specific logic

## Output
- List of applicable checks with evidence IDs

[reuse skill: attribute-based-check-applicability | when: attribute evaluation needed | provides: attribute-based applicability determination]
