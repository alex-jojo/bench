# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks (A-F) based on attributes like settlement region, channel, data access, onsite service, and tier.

## Possible Strategies
1. Map each check to its dependency on application attributes.
2. Use the inspect tool for all applicable checks.
3. Compile findings and evidence IDs from inspections.
4. Submit a report with decision logic based on findings.

## Retrieved Lessons
- **multi-select-pr06-r14**: Supplier application reviews require checking entity identity, account ownership, and settlement documents.
- **multi-select-pr06-r05**: Check applicability depends on attributes like settlement_channel (direct/platform) and data_access (none/personal).
- **multi-select-pr06-r08**: Direct settlement checks (C) apply when settlement_channel is direct. Onsite staff checks (F) apply when onsite_service is true.
- **multi-select-pr06-r12**: Data processing terms (E) are required for personal data access but not for none.
- **multi-select-pr06-r16**: Reports must include all applicable checks with findings and evidence IDs, and decisions must be approve or request_changes.

## Execution Checklist
1. **Identify applicable checks**:
   - **Check C** (Direct settlement documents): Applicable if `settlement_channel` is direct.
   - **Check F** (Onsite staff credentials): Applicable if `onsite_service` is true.
   - **Check A** (Entity identity): Applicable if `settlement_region` is overseas.
   - **Check B** (Account ownership): Applicable based on prior trajectories, but uncertain with current attributes.
   - **Check E** (Data processing terms): Not applicable if `data_access` is none.
   - **Check D** (Platform payment authorization): Not applicable if `settlement_channel` is direct.

2. **Inspect checks** using `inspect(application_id, check_id)` for each applicable check.
3. **Aggregate findings** and evidence IDs from successful inspections.
4. **Submit report** using `submit_report(application_id, report)` with:
   - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
   - `decision`: "approve" if all applicable findings are consistent; "request_changes" if any finding is defective.

## Cautions
- Always verify check applicability against the application's attributes.
- Do not assume checks are required based on prior experience; use the policy and current attributes.
- Submit only applicable checks in the report to avoid zero report credit.
- If a check's material is defective, continue inspecting other checks before submitting.

Current observations and environment feedback always override this skill.