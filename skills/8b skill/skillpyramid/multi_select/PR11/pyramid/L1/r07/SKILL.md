---
name: multi-select-pr11-r07
description: |
  Supplier Review Applicability Rules with Reused Attribute Check Logic
---

# Supplier Review Applicability Rules

## Purpose
Determine which checks (A-F) are applicable for supplier applications using attribute-based rules by reusing standardized applicability evaluation logic.

## When to Use
- When evaluating check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability check | provides: standardized applicability evaluation]

1. **Check Applicability**: Use the check-applicability-attribute-combinations skill to determine applicable checks based on attribute combinations.
2. **Inspect Checks**: For each applicable check, use `inspect(application_id, check_id)` to gather findings and evidence IDs.
3. **Submit Report**: After inspecting all applicable checks, submit the report with findings and evidence IDs.
   - If any finding is defective, use `request_changes`; otherwise, use `approve`.

## Verification
- Confirm that applicability decisions align with the check-applicability-attribute-combinations skill's logic
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Applicability rules are determined by the check-applicability-attribute-combinations skill
- No attribute dependencies beyond those explicitly documented in the referenced skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
