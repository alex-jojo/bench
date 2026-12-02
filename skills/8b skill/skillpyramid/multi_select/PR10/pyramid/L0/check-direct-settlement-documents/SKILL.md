---
name: check-direct-settlement-documents
description: |
  Verifies direct settlement documents when settlement_channel is "direct"
---

# Check Direct Settlement Documents

## Purpose
Confirms the presence and validity of direct settlement documents when the payment channel is direct.

## When to Use
- When `settlement_channel == "direct"`

## Inputs / Expected Context
- `settlement_channel` attribute value
- Application ID for inspection

## Workflow
1. **Check Channel**: Verify `settlement_channel` is "direct".
2. **Inspect Documents**: Use `inspect(application_id, "C")` to validate document number, issuer verification, and validity on the application date.
3. **Record Evidence**: Capture findings and evidence ID from the inspection result.

## Verification
- Confirm `settlement_channel` matches "direct".
- Ensure inspection returns a valid finding (e.g., "consistent" or "defective").

## Constraints / Guardrails
- Only applicable when `settlement_channel == "direct"`.
- Requires valid application ID for inspection.
- Does not handle platform settlements or other channels.

## Output
- Finding from Check C inspection (e.g., "consistent", "defective").
- Evidence ID from the inspection result.

[reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: direct settlement document verification]
