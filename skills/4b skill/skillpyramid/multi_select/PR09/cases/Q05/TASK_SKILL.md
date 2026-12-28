# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check (A–F) to relevant attributes.
2. Validate applicability based on attribute combinations.
3. Identify checks that require specific attribute values.

## Retrieved Lessons
- **multi-select-pr09-r09**: Check C (Direct settlement documents) applies when `settlement_channel = "direct"`. Check E (Data processing terms) applies when `data_access = "personal"`.
- **multi-select-pr09-r14**: Check B (Account ownership) applies when `supplier_tier = "premium"`. Check F (Onsite staff credentials) applies when `onsite_service = "true"`.
- **multi-select-pr09-r20**: Check C is always applicable when `settlement_channel = "direct"`. Check B is always applicable when `supplier_tier = "premium"`.

## Execution Checklist
1. **Check A (Entity Identity)**: Applicable when `supplier_tier = "premium"` (true). Inspect and verify applicant name matches credential.
2. **Check B (Account Ownership)**: Applicable when `supplier_tier = "premium"` (true). Inspect and verify account owner entity ID matches applicant's.
3. **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel = "direct"` (true). Inspect document validity and issuer verification.
4. **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service = "true"` (true). Inspect staff employer and qualification validity.

## Cautions
- Attribute values must explicitly match check requirements.
- If any check finds a defect (e.g., invalid document or invalid qualification), submit `request_changes`.
- Unresolved cases require further evidence or policy clarification.

Current observations and environment feedback always override this skill.