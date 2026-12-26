---
name: multi-select-pr09-r07
description: |
  Supplier Application Review Rules with Reuse of Atomic Checks A and F
---

# Supplier Application Review Rules

## Purpose
Apply applicability rules for supplier checks using atomic operations for entity identity (Check A) and onsite staff credentials (Check F).

## When to Use
- When evaluating check applicability based on policy constraints
- For trajectory R07 review patterns

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `supplier_tier` classification
- `settlement_channel` type
- `data_access` level

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always required or `onsite_service == true` | provides: Entity identity verification and onsite credential check]
2. For other checks:
   - If `supplier_tier == "standard"` → inspect Check B
   - If `settlement_channel == "platform"` → inspect Check D
   - If `data_access != "none"` → inspect Check E
   - If `settlement_channel == "direct"` → inspect Check C
3. Use `inspect()` for applicable checks
4. Submit findings via `submit_report`

## Verification
- Confirm atomic checks A and F are delegated through reuse
- Validate other checks follow their respective conditions

## Constraints / Guardrails
- Check A is always required (delegated to atomic skill)
- Check F depends solely on `onsite_service == true`
- Other checks follow their defined attribute dependencies
- Must inspect all applicable checks even if one fails

## Output
- Findings from atomic checks A and F
- Findings from other checks based on attribute conditions
- Evidence IDs from inspections
