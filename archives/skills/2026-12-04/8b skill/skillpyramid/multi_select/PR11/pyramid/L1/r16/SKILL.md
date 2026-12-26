---
name: check-applicability-attribute-combinations
description: |
  Determine applicability of checks based on attribute pairs (e.g., settlement_channel, data_access, onsite_service)
---

# Check Applicability Based on Attribute Combinations

## Purpose
Evaluate which checks (A-F) are applicable using combinations of up to two public attributes.

## When to Use
- When determining check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability evaluation | provides: reward status (1/0) for checks]

1. **Check B (Account Ownership)**: Apply if `settlement_channel == "direct"` (reward 1) or `supplier_tier == "premium"` (reward 1)
2. **Check D (Platform Payment Authorization)**: Skip if `settlement_channel == "direct"` (reward 0); apply if `settlement_channel == "platform"`
3. **Check E (Data Processing Terms)**: Skip if `data_access == "none"` (reward 0); apply if `data_access == "anonymous"` or `data_access == "personal"`
4. **Check C (Direct Settlement Documents)**: Apply if `settlement_channel == "direct"`
5. **Check F (Onsite Staff Credentials)**: Apply if `onsite_service == true`
6. **Check A (Entity Identity)**: Always apply (no attribute dependency observed)

## Verification
- Confirm reward 1 for applicable checks and reward 0 for inapplicable ones
- Validate against observed attribute combinations in historical trajectories

## Constraints / Guardrails
- Each check depends on at most two attributes
- Rules are fixed across applications
- No attribute dependencies beyond those explicitly documented

## Output
- Applicable check IDs with reward status (1 or 0)
- Evidence IDs from successful inspections
