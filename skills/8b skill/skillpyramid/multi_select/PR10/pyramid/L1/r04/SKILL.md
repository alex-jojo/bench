---
name: multi-select-pr10-r04
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules

## Purpose
Applies review rules to supplier applications, reusing Check C for direct settlements.

## When to Use
- When evaluating applicability of checks A, B, D, and C (for direct settlements)
- Requires `settlement_channel`, `application_id`, and attribute values

## Inputs / Expected Context
- `settlement_channel` attribute value
- `application_id` for inspection
- `supplier_tier`, `settlement_region`, and other relevant attributes

## Workflow
1. **Check Channel**: Verify `settlement_channel` value to determine applicable checks.
2. **Check D (Platform Payment Authorization)**:  
   [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement documents check]  
   - If `settlement_channel == "platform"`, inspect check D using `inspect(application_id, "D")`.
3. **Check A and B (Entity Identity, Account Ownership)**:  
   - Always inspect checks A and B regardless of other attributes.
4. **Check C (Direct Settlement Documents)**:  
   - If `settlement_channel == "direct"`, reuse `check-direct-settlement-documents` to validate documents.
5. **Submit Report**: Include findings from all applicable checks, using `submit_report` with evidence IDs.

## Verification
- Confirm `settlement_channel` matches expected values.
- Ensure all applicable checks (A, B, D, and C if direct) are inspected and documented.
- Validate findings match inspection results (e.g., "consistent" or "defective").

## Constraints / Guardrails
- Only applicable when `settlement_channel` is defined.
- Requires valid `application_id` for inspections.
- Check C is reused only when `settlement_channel == "direct"`.

## Output
- Report with findings from checks A, B, D (if applicable), and C (if direct).
- Evidence IDs from successful inspections.
- Decision: `approve` or `request_changes` based on defectiveness.
