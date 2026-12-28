# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting relevant checks based on public attributes and submit findings with a decision.

## Possible Strategies
1. Inspect checks based on public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. Apply checks A, B, D if their attributes match the application’s values.
3. Submit a report with findings and evidence IDs for applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes (e.g., name comparison).
- **Check B (Account Ownership)**: Required if `onsite_service` is true and `supplier_tier` is standard.
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel` is platform.
- **Check E (Data Processing Terms)**: Not applicable if `data_access` is 'none'.
- **Check C (Direct Settlement Documents)**: Not applicable if `settlement_channel` is platform.
- **Check F (Onsite Staff Credentials)**: Not applicable if `supplier_tier` is standard.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity (applicant name vs. credential).
2. **Check B**: Required if `onsite_service` is true and `supplier_tier` is standard. Inspect account ownership.
3. **Check D**: Required if `settlement_channel` is platform. Inspect platform payment authorization.
4. **Check E**: Not applicable if `data_access` is 'none'.
5. **Check C**: Not applicable if `settlement_channel` is platform.
6. **Check F**: Not applicable if `supplier_tier` is standard.

## Cautions
- Ensure checks are evaluated independently.
- Do not assume missing attributes affect applicability unless explicitly stated.
- If any check returns a defective finding (e.g., mismatch), use `request_changes`.

Current observations and environment feedback always override this skill.