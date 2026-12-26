---
name: multi-select-pr11-r08
description: |
  Applicability Rules for Supplier Review Checks with Reused Attribute Logic
---

# Applicability Rules for Supplier Review Checks

## Purpose
Determine which supplier review checks (A-F) are applicable based on attribute combinations using a shared evaluation logic.

## When to Use
- When assessing check applicability for supplier applications
- When attributes like settlement_channel, data_access, or onsite_service are present

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: check A is evaluated | provides: automatic applicability]  
[reuse skill: check-applicability-attribute-combinations | when: check B is evaluated | provides: entity ID comparison]  
[reuse skill: check-applicability-attribute-combinations | when: check C is evaluated | provides: settlement criteria]  
[reuse skill: check-applicability-attribute-combinations | when: check D is evaluated | provides: payment channel validation]  
[reuse skill: check-applicability-attribute-combinations | when: check E is evaluated | provides: data access evaluation]  
[reuse skill: check-applicability-attribute-combinations | when: check F is evaluated | provides: onsite service verification]

1. **Check A**: Always apply (no attribute dependency)
2. **Check B**: Apply if `applicant_entity_id` = `account_owner_entity_id`
3. **Check C**: Apply if `settlement_region` = "domestic" **and** `settlement_channel` = "direct"
4. **Check D**: Apply if `settlement_channel` = "platform"
5. **Check E**: Apply if `data_access` = "personal"
6. **Check F**: Apply if `onsite_service` = true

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
