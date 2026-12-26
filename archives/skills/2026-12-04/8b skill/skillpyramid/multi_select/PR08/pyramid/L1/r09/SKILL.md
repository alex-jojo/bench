---
name: multi-select-pr08-r09
description: |
  Supplier Application Review Rules with Settlement Channel Check
---

# Supplier Application Review Rules with Settlement Channel Check

## Purpose
Determines applicable checks for supplier applications using settlement_channel and other attributes.

## When to Use
Use this skill when reviewing supplier applications with settlement_channel, supplier_tier, onsite_service, or data_access attributes.

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")
- supplier_tier: string ("standard" or "premium")
- onsite_service: boolean
- data_access: string ("none", "anonymous", or "personal")

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]
2. If supplier_tier is "premium", apply Check B (Account Ownership)
3. If onsite_service is true, apply Check F (Onsite Staff Credentials)
4. Always apply Check A (Entity Identity)
5. For Check E (Data Processing Terms), apply when data_access is not "none"

## Verification
Confirm check applicability based on attribute values and inspection evidence.

## Constraints / Guardrails
- Requires settlement_channel to determine Check C/D applicability
- Does not handle checks dependent on more than two attributes
- Maintains original rules for Check B, F, and A

## Output
- check_id: applicable checks (A, B, C, D, E)
- evidence_id: from successful inspections
