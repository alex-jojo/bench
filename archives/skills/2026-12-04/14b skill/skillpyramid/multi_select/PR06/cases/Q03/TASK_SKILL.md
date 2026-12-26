# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by evaluating checks (A-F) based on the supplier's profile attributes and submitting a report with findings.

## Possible Strategies
1. Identify applicable checks based on the supplier's profile attributes.
2. Use the `inspect` function for each applicable check to gather findings and evidence.
3. Compile findings into a report and use `submit_report` to finalize the review.

## Retrieved Lessons
- **multi-select-pr06-r16**: Keywords like access, data, platform, and settlement align with checks E (data processing) and D (platform authorization).
- **multi-select-pr06-r04**: Mentions "current" and "report" which suggest dynamically evaluating checks based on the supplier's profile and submitting findings.
- **multi-select-pr06-r02**: Confirmed that Check D applies when `settlement_channel: platform`, Check E applies when `data_access: personal`, and Check F applies when `onsite_service: true`.
- **multi-select-pr06-r06**: Suggests Check B may be required when `supplier_tier: premium` and Check A may be always required.

## Execution Checklist
1. **Identify applicable checks**:
   - **Check D (Platform payment authorization)**: Apply when `settlement_channel` is "platform" (current profile: platform).
   - **Check E (Data processing terms)**: Apply when `data_access` is "personal" (current profile: personal).
   - **Check F (Onsite staff credentials)**: Apply when `onsite_service` is true (current profile: true).
   - **Check B (Account ownership)**: Apply when `supplier_tier` is "premium" (current profile: premium).
   - **Check A (Entity identity)**: Apply based on provisional rules (always required until further evidence).

2. **Inspect applicable checks**:
   - Use `inspect("P1", "D")`, `inspect("P1", "E")`, `inspect("P1", "F")`, `inspect("P1", "B")`, and `inspect("P1", "A")` to gather findings and evidence IDs.

3. **Compile findings**:
   - Create a report object with an array of checks, each containing `check_id`, `finding`, and `evidence_id`.
   - Use `submit_report("P1", report)` to submit the findings.

4. **Decision logic**:
   - If any finding is defective (e.g., "platform_authorization_invalid", "data_terms_missing", "onsite_qualification_invalid", "account_owner_mismatch", "subject_identity_mismatch"), set the decision to `request_changes`.
   - If all findings are consistent, set the decision to `approve`.

## Cautions
- Ensure inspections are only performed for checks that apply based on the supplier's profile attributes.
- Avoid duplicate or extra report entries, as they earn zero credit.
- Use the correct `application_id` for all function calls.
- Complete all applicable checks even if a defect is found, and reserve one call for submission.

Current observations and environment feedback always override this skill.