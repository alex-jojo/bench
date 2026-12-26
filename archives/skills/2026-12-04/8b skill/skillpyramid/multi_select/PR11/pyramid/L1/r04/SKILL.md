---
name: multi-select-pr11-r04
description: |
  Determine check applicability by delegating to attribute combination rules
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluate check applicability using a shared attribute combination logic to ensure consistency across applications.

## When to Use
- When determining which checks (A-F) apply to a supplier application
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute combinations are present | provides: applicability determination]

1. **Check Applicability**: Use the shared skill to determine which checks apply based on attribute pairs
2. **Submit Report**: Include applicable checks with findings and evidence IDs from the shared skill's evaluation
3. **Decision**: Use `request_changes` if any findings are defective, otherwise `approve`

## Verification
- Confirm applicability decisions match the shared skill's output
- Validate against historical trajectories for consistency

## Constraints / Guardrails
- Delegates to a fixed, reusable logic for attribute-based applicability
- No attribute dependencies beyond those defined in the shared skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
