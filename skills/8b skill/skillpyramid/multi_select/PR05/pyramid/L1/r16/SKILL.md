---
name: check-applicability-by-attributes
description: |
  Determines applicable checks by reusing attribute-based applicability evaluation
---

# Check Applicability by Attributes

## Purpose
Evaluates which checks are applicable by reusing a shared attribute-based determination skill

## When to Use
- When assessing check requirements for a supplier application
- When determining inspection scope using standardized attribute evaluation

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Extract Attributes**: Identify the five public attributes from the application
2. [reuse skill: attribute-based-check-applicability | when: attributes extracted | provides: applicability determination]
3. **Compile Results**: Create list of applicable checks from shared evaluation
4. **Prepare Findings**: Gather evidence IDs for all applicable checks

## Verification
- Confirm checks are selected through shared attribute evaluation
- Ensure no conditions outside the five public attributes are used

## Constraints / Guardrails
- Only uses settlement_channel, data_access, supplier_tier, onsite_service, and settlement_region
- No task-specific logic or workflow modifications
- Follows two-attribute maximum dependency policy per check

## Output
- Array of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
