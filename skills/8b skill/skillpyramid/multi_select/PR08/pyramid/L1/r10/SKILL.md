---
name: multi-select-pr08-r10
description: |
  Supplier Application Review Rules with Reuse of Settlement Channel Check
---

# Supplier Application Review Rules with Reuse

## Purpose
Applies review checks to supplier applications based on attributes like settlement_channel, onsite_service, data_access, and supplier_tier. Delegates settlement-channel-specific checks to a shared skill.

## When to Use
Use this skill when reviewing supplier applications with attributes that determine applicability of checks C, D, F, E, B, and A.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- onsite_service: boolean
- data_access: "none", "anonymous", or "personal"
- supplier_tier: "standard" or "premium"

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" or "platform" | provides: Check C or D applicability]
   - If settlement_channel is "direct", inspect Check C
   - If settlement_channel is "platform", inspect Check D
2. If onsite_service == true, inspect Check F
3. If data_access != "none", inspect Check E
4. If supplier_tier == "premium", inspect Checks B and A
5. Submit report with applicable checks and findings

## Verification
Confirm that:
- Check C/D is inspected based on settlement_channel
- Check F is inspected when onsite_service == true
- Check E is inspected when data_access != "none"
- Checks B/A are inspected for premium-tier suppliers
- All findings include valid evidence IDs

## Constraints / Guardrails
- Requires valid settlement_channel value for checks C/D
- Does not handle invalid settlement_channel values
- Maintains distinct workflows for non-settlement-channel checks

## Output
- check_id: C, D, F, E, B, or A (as applicable)
- finding: inspection result (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
