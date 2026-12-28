# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on profile attributes.

## Possible Strategies
1. Inspect each check (A-F) against the supplier's profile attributes.
2. Determine applicability of each check based on the five public attributes.
3. Submit a report with findings and decision (approve/request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable when `data_access` is `none` (applies here).
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is `standard` and `data_access` is `none` (applies here).
- **Check D (Platform Payment Authorization)**: Applicable when `settlement_channel` is `platform` (applies here).
- **Check E (Data Processing Terms)**: Not applicable when `data_access` is `none` (does not apply here).
- **Check C (Direct Settlement Documents)**: Not applicable when `settlement_channel` is `platform` (does not apply here).
- **Check F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is `false` (does not apply here).

## Execution Checklist
1. **Inspect Check A**: Verify entity identity (data_access = none). Finding: consistent (evidence_id: M1).
2. **Inspect Check B**: Verify account ownership (supplier_tier = standard, data_access = none). Finding: account owner mismatch (evidence_id: M2).
3. **Inspect Check D**: Verify platform payment authorization (settlement_channel = platform). Finding: consistent (evidence_id: M4).
4. **Submit Report**: Include checks A, B, D. Decision: request_changes (due to Check B defect).

## Cautions
- Ensure checks are evaluated against the correct attributes.
- Do not assume checks are required based on names alone.
- Use the provided tools to inspect and submit findings.
- Complete all checks even if defects are found.