---
name: multi-select-pr11-r11
description: |
  Determine check applicability by delegating to attribute-based rules
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluate which checks (A-F) are applicable using attribute-based rules from a shared skill.

## When to Use
- When determining check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute combinations are present | provides: applicability decisions]

## Verification
- Confirm reward 1 for applicable checks and reward 0 for inapplicable ones
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Delegates to fixed rules in check-applicability-attribute-combinations
- No attribute dependencies beyond those explicitly documented in the shared skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
