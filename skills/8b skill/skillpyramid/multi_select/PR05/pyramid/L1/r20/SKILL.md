---
name: multi-select-pr05-r20
description: |
  Supplier Application Check Applicability Rules with Reuse
---

## Purpose
Evaluates check applicability for supplier applications using attribute-based rules and reuse of shared functionality

## When to Use
- When determining which checks to inspect for a supplier application
- When applying specific applicability rules for standard-tier suppliers

## Inputs / Expected Context
- settlement_channel (platform/direct)
- data_access (none/anonymous/personal)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. [reuse skill: attribute-based-check-applicability | when: attribute-based evaluation | provides: check applicability]
2. **Special Case Handling**:
   - For standard-tier suppliers with no data access, inspect checks A and B
   - For domestic direct settlements, inspect check C
3. **Submit Report**:
   - Include findings and evidence IDs from applicable checks
   - Use approve if all required checks pass, otherwise request changes

## Verification
- Confirm checks are selected based on attribute combinations from shared skill
- Ensure special case rules are applied when conditions match

## Constraints / Guardrails
- Relies on attribute-based-check-applicability for core evaluation
- Only applies special case rules to standard-tier suppliers
- Follows two-attribute maximum dependency policy per check

## Output
- List of applicable checks with evidence IDs
- Decision to approve or request changes based on findings
