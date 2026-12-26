---
name: multi-select-pr08-r16
description: |
  Supplier Application Review Rules with Reuse
---

# Supplier Application Review Rules

## Purpose
Applies review checks to supplier applications using attribute-based rules and reusable components for settlement channel validation.

## When to Use
Use this skill when reviewing supplier applications with attributes like settlement_channel, data_access, and onsite_service.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- data_access: "none", "anonymous", or "personal"
- onsite_service: boolean
- supplier_tier: "standard" or "premium"

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C/D applicability]
2. If data_access is "personal", apply Check E (Data Processing Terms)
3. Always apply Check A (Entity Identity) and Check B (Account Ownership)
4. If onsite_service is true, apply Check F (Onsite Staff Credentials)
5. Collect findings from all applicable checks
6. Submit report with findings and evidence IDs

## Verification
Confirm:
- Correct check applicability based on settlement_channel (via reuse)
- Check E applies when data_access is "personal"
- Checks A and B are always applied
- Check F applies when onsite_service is true

## Constraints / Guardrails
- Requires valid settlement_channel value for reuse skill
- Does not handle checks beyond C, D, E, A, B, F
- Maintains original attribute dependency logic

## Output
- check_id: applicable checks (A, B, C/D, E, F)
- evidence_id: from successful inspections
- decision: "approve" or "request_changes"
