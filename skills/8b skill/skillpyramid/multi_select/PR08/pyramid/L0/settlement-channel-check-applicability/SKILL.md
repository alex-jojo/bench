---
name: settlement-channel-check-applicability
description: |
  Determines applicable check (C or D) based on settlement_channel attribute
---

# Settlement Channel Check Applicability

## Purpose
Identifies whether Check C (Direct Settlement Documents) or Check D (Platform Payment Authorization) applies based on the settlement_channel attribute.

## When to Use
Use this skill when evaluating applications with a settlement_channel attribute of "direct" or "platform".

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")

## Workflow
1. If settlement_channel is "direct":
   - [reuse skill: settlement-channel-check-applicability | when: direct channel | provides: check C applicability]
   - Inspect Check C (Direct Settlement Documents)
   - Verify document number, issuer verification, and validity
   - Return check_id "C" with findings and evidence_id
2. If settlement_channel is "platform":
   - [reuse skill: settlement-channel-check-applicability | when: platform channel | provides: check D applicability]
   - Inspect Check D (Platform Payment Authorization)
   - Verify authorizing entity and signature verification
   - Return check_id "D" with findings and evidence_id
3. If settlement_channel is invalid or unspecified:
   - Return error: "Invalid settlement_channel value"

## Verification
Confirm the settlement_channel value and ensure the correct check is applied based on the value. Validate that inspection results include proper findings and evidence IDs.

## Constraints / Guardrails
- Only valid for settlement_channel values of "direct" or "platform"
- Requires complete settlement_channel attribute for proper evaluation
- Does not handle other checks (A, B, E, F)

## Output
- check_id: "C" or "D" based on settlement_channel
- finding: result of inspection (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
