---
name: supplier-application-check-applicability-rules
description: |
  Unified rules for determining applicability of checks A-F based on public attributes
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks (A-F) apply to a supplier application based on public attributes like `settlement_channel`, `data_access`, `supplier_tier`, and `onsite_service`.

## When to Use
- When evaluating a supplier application's compliance requirements
- When determining which checks to inspect for a given application
- When generating a report with findings and evidence IDs

## Inputs / Expected Context
- Application attributes: `settlement_channel`, `data_access`, `supplier_tier`, `onsite_service`
- Historical inspection results for checks A-F
- Trajectory-specific evidence IDs and findings

## Workflow
1. **Check A (Entity Identity)**: Always required. No explicit attribute dependency observed.
2. **Check B (Account Ownership)**: Required if `supplier_tier == "standard"` or `data_access == "anonymous"`.
3. **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.
4. **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`. Excluded if `settlement_channel == "direct"`.
5. **Check E (Data Processing Terms)**: Required if `data_access == "personal"`.
6. **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.

7. **Inspect applicable checks** based on attribute values.
8. **Collect findings** from successful inspections (e.g., `finding: "consistent"`, `evidence_id: "M1"`).
9. **Submit report** with all applicable checks and findings.

## Verification
- Confirm that all applicable checks are included in the report.
- Validate that findings match inspection results.
- Ensure `approve` is used if all findings are consistent; use `request_changes` if any findings are defective.

## Constraints / Guardrails
- Each check depends on **at most two attributes** (per policy).
- A single example cannot establish universal rules (e.g., `always` or `never`).
- Defective findings (e.g., `account_owner_mismatch`) do not invalidate applicability but may require `request_changes`.
- **Unresolved cases**: 
  - Check B may depend on `supplier_tier` or `data_access` (untested).
  - Check D and E may depend on additional attributes (unconfirmed).

## Output
- Report with checks A-F, their findings, and evidence IDs.
- Decision: `approve` (if all findings are consistent) or `request_changes` (if any findings are defective).
