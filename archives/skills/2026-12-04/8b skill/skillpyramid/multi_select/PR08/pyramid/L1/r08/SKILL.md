---
name: multi-select-pr08-r08
description: |
  Supplier Application Review Rules with Reuse
---

# Supplier Application Review Rules with Reuse

## Purpose
Provides rules for determining applicable checks in supplier application reviews, delegating settlement-channel-specific checks to a shared skill.

## When to Use
Use this skill when evaluating supplier applications with attributes like settlement_channel, data_access, onsite_service, and supplier_tier. Delegates settlement-channel checks to a shared skill.

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")
- data_access: string ("none", "anonymous", or "personal")
- onsite_service: boolean
- supplier_tier: string ("standard" or "premium")

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]
   - Uses shared skill to determine applicability of Check C (Direct Settlement Documents) or Check D (Platform Payment Authorization)
2. If data_access is "personal":
   - Inspect Check E (Data processing terms)
3. If onsite_service is true and supplier_tier is "premium":
   - Inspect Check F (Onsite staff credentials)
4. Always inspect Checks A (Entity identity) and B (Account ownership) unless dependencies are explicitly confirmed

## Verification
Confirm that:
- Settlement-channel checks are delegated to the shared skill
- Data_access determines Check E applicability
- Onsite_service and supplier_tier determine Check F applicability
- Checks A and B are always inspected unless dependencies are validated

## Constraints / Guardrails
- Requires valid settlement_channel value for shared skill delegation
- Only valid for settlement_channel values of "direct" or "platform"
- Maintains distinct workflows for non-settlement-channel checks (A, B, E, F)

## Output
- check_id: "C", "D", "E", "F", "A", or "B" based on attributes
- finding: result of inspection (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
