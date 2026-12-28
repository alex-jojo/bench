# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings and decision based on the supplier's attributes and check applicability rules.

## Possible Strategies
1. Inspect checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply checks that depend on at most two attributes.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, no attribute dependency (multi-select-pr06-r10, multi-select-pr06-r19).
- **Check B (Account Ownership)**: Always required, no attribute dependency (multi-select-pr06-r10, multi-select-pr06-r19).
- **Check D (Platform Payment Authorization)**: Applies when `settlement_channel = "platform"` (multi-select-pr06-r19, multi-select-pr06-r18).
- **Check E (Data Processing Terms)**: Applies when `data_access = "personal"` (multi-select-pr06-r19, multi-select-pr06-r04).
- **Check C (Direct Settlement Documents)**: Does not apply when `settlement_channel = "platform"` (multi-select-pr06-r19, multi-select-pr06-r18).
- **Check F (Onsite Staff Credentials)**: Does not apply when `onsite_service = false` (multi-select-pr06-r19, multi-select-pr06-r18).

## Execution Checklist
1. **Inspect Check A** (Entity Identity):
   - **Action**: `inspect("P1", "A")`
   - **Check**: Always required, no attribute dependency.
   - **Evidence**: Use material_handle "M1".

2. **Inspect Check B** (Account Ownership):
   - **Action**: `inspect("P1", "B")`
   - **Check**: Always required, no attribute dependency.
   - **Evidence**: Use material_handle "M2".

3. **Inspect Check D** (Platform Payment Authorization):
   - **Action**: `inspect("P1", "D")`
   - **Check**: Applies when `settlement_channel = "platform"`.
   - **Evidence**: Use material_handle "M4".

4. **Inspect Check E** (Data Processing Terms):
   - **Action**: `inspect("P1", "E")`
   - **Check**: Applies when `data_access = "personal"`.
   - **Evidence**: Use material_handle "M5".

5. **Submit Report**:
   - **Action**: `submit_report("P1", { "checks": [...], "decision": "approve" })`
   - **Checks**: Include A, B, D, E if consistent.
   - **Decision**: "approve" if all checks are consistent; "request_changes" if any check is defective.

## Cautions
- **Check C** and **Check F** are not applicable in this case due to attribute mismatches.
- Always verify attribute dependencies before inspection.
- Current observations and environment feedback always override this skill.
- Ensure all applicable checks are inspected even if a defect is found.