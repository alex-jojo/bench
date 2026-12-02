---
name: multi-select-pr11-r10
description: |
  Determine check applicability using attribute combinations with reusable logic
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluate which checks (A-F) apply using attribute combinations by reusing shared logic from check-applicability-attribute-combinations.

## When to Use
- When determining check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
1. [reuse skill: check-applicability-attribute-combinations | when: evaluate applicability | provides: attribute-based check rules]
2. Use returned reward status (1 or 0) to determine check applicability
3. For applicable checks, perform inspections in any order
4. Submit report with applicable checks and evidence IDs

## Verification
- Confirm reward 1 for applicable checks and reward 0 for inapplicable ones
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Each check depends on at most two attributes
- Rules are fixed across applications
- No attribute dependencies beyond those documented in the shared skill

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
