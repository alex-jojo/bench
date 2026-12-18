---
name: check-applicability-attributes
description: |
  Determines applicable checks based on five public attributes using a reusable attribute evaluation skill
---

# Check Applicability Attributes

## Purpose
Evaluates which checks are applicable based on supplier application attributes by reusing a standardized attribute evaluation skill

## When to Use
- When assessing check requirements based on attribute combinations
- When determining inspection scope according to policy constraints

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
[reuse skill: attribute-based-check-applicability | when: attribute evaluation | provides: basic applicability determination]

## Verification
- Confirm checks are selected through delegated attribute evaluation
- Ensure no conditions outside the five public attributes are used

## Constraints / Guardrails
- Only uses settlement_channel, data_access, supplier_tier, onsite_service, and settlement_region
- No task-specific logic or workflow modifications
- Follows two-attribute maximum dependency policy per check

## Output
- Array of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
