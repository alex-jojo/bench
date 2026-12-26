---
name: multi-select-pr04-r08
description: |
  Supplier Application Review Rules with Entity Identity Check
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications based on predefined applicability rules.

## When to Use
When reviewing supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Credential verification records
- Staff qualification records

## Workflow
1. [reuse skill: check-entity-identity | when: Always required | provides: Entity identity verification]
2. Check F (Onsite staff credentials) if `onsite_service` is `true`:
   - Verify employer entity ID matches application
   - Confirm qualification validity through inspection
3. Check B (Account ownership) if `supplier_tier` is `premium`:
   - Compare account owner's entity ID with applicant's
   - Validate ownership through inspection
4. Evaluate other checks based on attribute combinations:
   - Check C/D if `settlement_channel` is `platform`
   - Check E if `data_access` is `personal`

## Verification
Confirm all required checks are inspected with valid evidence IDs. Defective findings require request_changes.

## Constraints / Guardrails
- Always inspect Check A (Entity Identity)
- Check F depends on `onsite_service` being `true`
- Check B depends on `supplier_tier` being `premium`
- Other checks require attribute-based evaluation
- No check may be inspected more than once

## Output
Report with findings, evidence IDs, and decision (approve/request_changes)
