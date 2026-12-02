---
name: supplier-application-check-applicability-rules
description: |
  Unified rules for determining applicability of checks A-F based on public attributes
---

# Supplier Application Check Applicability Rules

## Purpose
Define conditions for when each of the six checks (A-F) apply to a supplier application, based on public attributes.

## When to Use
Use this skill to determine which checks must be inspected for any supplier application, using the following attribute-based rules.

## Inputs / Expected Context
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)
- `settlement_region` (domestic/overseas)

## Workflow
1. **Always Required Checks**:
   - **Check A (Entity Identity)**: Always required (no attribute dependency).
   - **Check B (Account Ownership)**: Always required (no attribute dependency).

2. **Conditional Checks**:
   - **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.
   - **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.
   - **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.
   - **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.

3. **Mutual Exclusivity**:
   - Check C and D are mutually exclusive (only one applies per application).

4. **Unresolved Dependencies**:
   - Check B may depend on `supplier_tier` (premium vs. standard), but this is not universally confirmed.
   - Check E may depend on `supplier_tier` or `settlement_region`, but this is not fully validated.
   - Check F may depend on `supplier_tier`, but this is not confirmed.

5. **Procedure**:
   - Inspect all always-required checks (A, B) first.
   - Inspect conditional checks based on attribute values.
   - Complete all applicable checks even after defects (per policy).
   - Submit findings with evidence IDs from successful inspections.

## Verification
- Confirm that all applicable checks are inspected and reported.
- Validate that findings are consistent with attribute-based rules.
- Use `request_changes` if any defective findings are detected (e.g., mismatched entity IDs, invalid credentials).

## Constraints / Guardrails
- Rules are based on observed patterns across multiple trajectories.
- Single examples cannot establish "always/never" rules for unresolved dependencies.
- Checks C and D are mutually exclusive; only one should be applied per application.
- Always inspect checks A and B regardless of attributes.

## Output
- List of applicable checks with findings and evidence IDs.
- Decision: `approve` if all findings are valid, `request_changes` if defects are found.
