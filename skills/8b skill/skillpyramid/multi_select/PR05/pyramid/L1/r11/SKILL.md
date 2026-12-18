---
name: determine-check-applicability
description: |
  Evaluates check applicability by reusing attribute-based evaluation logic
---

# Determine Check Applicability

## Purpose
Evaluates which checks are applicable by reusing standardized attribute evaluation logic

## When to Use
- When assessing check requirements for a supplier application
- When selecting checks based on attribute values

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Extract Attributes**: Identify the five public attributes from the application
2. [reuse skill: attribute-based-check-applicability | when: attribute evaluation required | provides: standardized attribute checks]
3. **Generate Report**: Create findings with evidence IDs for applicable checks

## Verification
- Confirm checks are selected using standardized attribute evaluation
- Ensure no checks are included that don't match defined conditions

## Constraints / Guardrails
- Only uses the five public attributes
- Follows policy of at most two attribute dependencies per check
- Delegates attribute evaluation to standardized skill

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes
