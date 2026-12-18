# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on five public attributes, inspecting required evidence, and submitting a review decision (approve/request_changes).

## Possible Strategies
1. Determine applicable checks using attribute-based rules:
   - **Check A (Entity identity)**: Applicable if applicant's name matches credential (supplier_name in profile).
   - **Check D (Platform payment authorization)**: Applicable if settlement_channel is platform.
   - **Check F (Onsite staff credentials)**: Applicable if onsite_service is true.
2. Inspect all applicable checks to collect findings and evidence IDs.
3. Submit a report with findings and decision based on inspection results.

## Retrieved Lessons
- **multi-select-pr05-r02**: Attribute-based checks depend on up to two attributes (e.g., settlement_channel for Check D, onsite_service for Check F).
- **multi-select-pr05-r13**: Defective findings (e.g., platform_authorization_invalid) require request_changes but do not halt remaining checks.
- **multi-select-pr05-r17**: Use inspect(application_id, check_id) for material verification and submit_report for final decision.

## Execution Checklist
1. **Determine Applicability**:
   - Check A: Compare supplier_name ("S1") with credential (material M1).
   - Check D: Verify platform payment authorization (material M4) due to settlement_channel: platform.
   - Check F: Validate onsite staff credentials (material M6) due to onsite_service: true.

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "D")` to check platform authorization.
   - Call `inspect("P1", "F")` to validate onsite staff credentials.

3. **Collect Findings**:
   - Record `finding` (e.g., "consistent" or "subject_identity_mismatch") and `evidence_id` from each inspection.

4. **Submit Report**:
   - If any finding is defective (e.g., "platform_authorization_invalid"), use `request_changes`.
   - If all findings are consistent, use `approve`.

## Cautions
- **Attribute Dependencies**: Checks are Boolean functions of up to two attributes (e.g., Check D depends on settlement_channel).
- **Defective Material**: Inspect defective findings (e.g., "data_terms_missing") but continue checking other applicable checks.
- **No Reuse**: Directly use `inspect` and `submit_report` without relying on external skills.

Current observations and environment feedback always override this skill.