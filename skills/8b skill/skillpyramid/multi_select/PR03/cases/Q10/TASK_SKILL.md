# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications using attribute-based conditions, inspect materials, and submit a decision based on findings.

## Possible Strategies
1. Always execute **Check A (Entity Identity)** as a mandatory prerequisite.
2. Inspect **Check C (Direct Settlement Documents)** if `settlement_channel == "direct"`.
3. Inspect **Check E (Data Processing Terms)** if `data_access == "personal"`.
4. Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.
5. Skip **Check B (Account Ownership)** and **Check D (Platform Payment Authorization)** unless specific conditions (e.g., `supplier_tier == "premium"`, `settlement_channel == "platform"`) are met.
6. Collect findings and evidence IDs from all applicable checks.
7. Submit a report with findings and decision (`approve` or `request_changes`).

## Retrieved Lessons
- **Check A** is always required, regardless of attributes (from `multi-select-pr03-r17` and `multi-select-pr03-r19`).
- **Check C**, **E**, and **F** are conditionally required based on `settlement_channel`, `data_access`, and `onsite_service` (from `multi-select-pr03-r07` and `multi-select-pr03-r17`).
- **Check B** and **D** are not required for this application due to `supplier_tier == "standard"` and `settlement_channel == "direct"` (from `multi-select-pr03-r04`).

## Execution Checklist
1. **Inspect Check A** (Entity Identity) using `inspect("P1", "A")`:
   - Verify applicant name matches credential.
   - Evidence ID: `M1`.
2. **Inspect Check C** (Direct Settlement Documents) using `inspect("P1", "C")`:
   - Validate document number, issuer verification, and validity on application date.
   - Evidence ID: `M3`.
3. **Inspect Check E** (Data Processing Terms) using `inspect("P1", "E")`:
   - Confirm purpose limitations, access controls, and deletion terms are present.
   - Evidence ID: `M5`.
4. **Inspect Check F** (Onsite Staff Credentials) using `inspect("P1", "F")`:
   - Verify staff member's employer and credential validity.
   - Evidence ID: `M6`.
5. **Submit Report** using `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`:
   - Include findings and evidence IDs from all applicable checks.
   - Decision: `approve` if all findings are consistent; `request_changes` if any defective findings exist.

## Cautions
- **Check A must always be executed first** and cannot be skipped (from `multi-select-pr03-r17`).
- **Conditional checks depend strictly on attribute values** (e.g., `settlement_channel == "direct"` for Check C).
- **Do not inspect irrelevant checks** (e.g., Check B or D) unless their conditions are explicitly met.
- **Budget constraints**: Reserve one call for submission; avoid redundant inspections.

Current observations and environment feedback always override this skill.