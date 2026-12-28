# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on public attributes and inspection findings.

## Possible Strategies
1. Identify applicable checks using the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Inspect each applicable check using the `inspect` tool.
3. Submit a report with findings and decision based on inspection results.

## Retrieved Lessons
- **Check E (Data Processing Terms)**: Applicable when `data_access` is `personal` (current case).
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is `direct` and `data_access` is not `none` (current case).
- **Check A (Entity Identity)**: Always required.
- **Check B (Account Ownership)**: Always required.
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is `true` (current case).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Always required. Inspect account ownership.
3. **Check C**: Applicable due to `settlement_channel="direct"` and `data_access="personal"`. Inspect direct settlement documents.
4. **Check E**: Applicable due to `data_access="personal"`. Inspect data processing terms.
5. **Check F**: Applicable due to `onsite_service=true`. Inspect onsite staff credentials.

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use the `submit_report` tool with findings and evidence IDs from successful inspections.
- If any check shows a defective finding (e.g., mismatch), use `request_changes`; otherwise, use `approve`.

Current observations and environment feedback always override this skill.