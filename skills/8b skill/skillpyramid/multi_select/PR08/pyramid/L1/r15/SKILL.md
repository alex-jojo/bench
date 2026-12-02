---
name: check-applicability-settlement-channel
description: |
  Determines applicable checks based on settlement_channel attribute
---

# Check Applicability Based on Settlement Channel

## Purpose
Identifies whether Check C (Direct Settlement Documents) or Check D (Platform Payment Authorization) applies based on the settlement_channel attribute.

## When to Use
Use this skill when evaluating applications with a settlement_channel attribute of "direct" or "platform".

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")

## Workflow
1. [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: applicable check ID]
2. Return check_id, finding, and evidence_id from the shared skill's inspection results

## Verification
Confirm the settlement_channel value and ensure the correct check is applied based on the value. Validate that inspection results include proper findings and evidence IDs.

## Constraints / Guardrails
- Only valid for settlement_channel values of "direct" or "platform"
- Requires complete settlement_channel attribute for proper evaluation
- Does not handle other checks (A, B, E, F)

## Output
- check_id: "C" or "D"
- finding: result of inspection
- evidence_id: identifier from inspection material
