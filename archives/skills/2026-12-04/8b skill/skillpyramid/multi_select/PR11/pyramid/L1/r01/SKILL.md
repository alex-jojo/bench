---
name: multi-select-pr11-r01
description: |
  Supplier Application Check Applicability Delegate using shared attribute logic
---

# Supplier Application Check Applicability Delegate

## Purpose
Determine applicable checks (A-F) for supplier applications by delegating to a shared attribute-based evaluation skill.

## When to Use
- When assessing check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability checks | provides: applicability decisions]

1. Delegates to `check-applicability-attribute-combinations` for standardized attribute-based applicability evaluation
2. Receives reward status (1/0) for each check based on attribute combinations
3. Returns applicable check IDs and associated evidence IDs from the shared skill

## Verification
- Confirm delegation to the shared skill
- Validate reward status matches attribute combination rules
- Ensure evidence IDs are properly propagated from the shared skill

## Constraints / Guardrails
- Relies on fixed rules from `check-applicability-attribute-combinations`
- No attribute dependencies beyond those documented in the shared skill
- Must use exact check IDs (A-F) as defined in the shared skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
