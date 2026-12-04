# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications based on settlement region, channel, data access, and tier attributes.

## Possible Strategies
1. Map each check (A-F) to attributes from the application profile.
2. Use the inspect function to evaluate applicable checks.
3. Submit findings with a decision based on inspection results.

## Retrieved Lessons
- **supplier-application-review-process**: Conditional checks depend on attributes like data access (personal), settlement channel (platform), and tier (standard).
- **multi-select-pr10-r16**: Prioritize checks for platform settlements and personal data access.
- **multi-select-pr10-r17**: Verify domestic settlement region and personal data access requirements.

## Execution Checklist
1. **Identify applicable checks**:
   - Check A (Entity identity) applies when `data_access ≠ none` (current: personal).
   - Check B (Account ownership) is always required (no attribute dependency observed).
   - Check D (Platform payment authorization) applies when `settlement_channel: platform` (current: platform).
   - Check E (Data processing terms) applies when `data_access: personal` (current: personal).
   - Check C (Direct settlement documents) and F (Onsite staff credentials) are not applicable (channel is platform, onsite_service is false).

2. **Inspect applicable checks**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "B")` to confirm account ownership.
   - Call `inspect("P1", "D")` to verify platform authorization.
   - Call `inspect("P1", "E")` to confirm data terms.

3. **Compile findings**:
   - Use returned `finding` and `evidence_id` from inspections.
   - If any finding is defective (e.g., "platform_authorization_invalid" or "data_terms_missing"), request changes.

4. **Submit report**:
   - Use `submit_report("P1", { checks: [...], decision: "approve" or "request_changes" })`.

## Cautions
- Only inspect checks applicable to the current profile (platform channel, personal data access).
- Do not assume checks are required if attributes do not match conditions.
- Reserve one call for submission to avoid budget exhaustion.

Current observations and environment feedback always override this skill.