# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications using conditional checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).

## Possible Strategies
1. Map each check (A-F) to its conditional attributes using the organization's policy.
2. Inspect checks that match the supplier's profile attributes.
3. Compile findings and evidence IDs from inspections.
4. Submit report with decision based on material consistency.

## Retrieved Lessons
- **multi-select-pr05-r19**: Emphasizes alignment between application attributes (e.g., data_access: personal, settlement_channel: direct) and check applicability.
- **multi-select-pr05-r09**: Highlights conditional evaluation of checks like E (data processing terms) when data_access is personal.
- **multi-select-pr05-r11**: Focuses on determining check applicability through attribute-based logic, not check names.
- **multi-select-pr05-r15**: Outlines the report submission workflow with evidence IDs and decision logic.
- **multi-select-pr05-r02**: Stresses strict adherence to the organization's fixed policy for check applicability.

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check C (Direct settlement documents) applies when settlement_channel is direct.
   - Check E (Data processing terms) applies when data_access is personal.
   - Check B (Account ownership) applies when data_access is personal.
   - Check A (Entity identity) is tentatively required for all applications.
   - Check D (Platform payment authorization) and F (Onsite staff credentials) are not applicable based on current profile attributes.

2. **Execute Inspections**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "B")` to validate account ownership.
   - Call `inspect("P1", "C")` to validate direct settlement documents.
   - Call `inspect("P1", "E")` to verify data processing terms.

3. **Compile Findings**:
   - Use returned `finding` and `evidence_id` from inspections.
   - If any finding is defective (e.g., "subject_identity_mismatch", "direct_settlement_material_invalid", "data_terms_missing"), request changes.

4. **Submit Report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`.
   - Ensure only applicable checks (A, B, C, E) are included.

## Cautions
- Do not assume check applicability based on check names (e.g., "Platform payment authorization" is not applicable for direct settlement).
- Always verify check conditions against the supplier's profile attributes.
- Avoid redundant inspections (e.g., re-inspecting check C after first inspection).
- Ensure the report includes only applicable checks and their evidence IDs.
- If any applicable check has a defective finding, use "request_changes" as the decision.

Current observations and environment feedback always override this skill.