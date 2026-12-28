# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications and submit a report with findings and decision based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
Evaluate each check (A-F) against the five attributes to determine applicability. Checks are Boolean functions of at most two attributes.

## Retrieved Lessons
- Checks are Boolean functions of at most two attributes (multi-select-pr04-r16, multi-select-pr04-r19)
- Data access (personal) and onsite service (true) are critical attributes (multi-select-pr04-r10)
- Settlement channel (direct) and region (domestic) influence document validity (multi-select-pr04-r19)

## Execution Checklist
1. **Check A (Entity Identity)**: Always required. Verify applicant's name matches credential.
2. **Check B (Account Ownership)**: Always required. Verify account owner's entity ID matches applicant's.
3. **Check C (Direct Settlement Documents)**: Required when settlement_channel = "direct".
4. **Check E (Data Processing Terms)**: Required when data_access = "personal".
5. **Check F (Onsite Staff Credentials)**: Required when onsite_service = "true".

## Cautions
- Checks are independent; repeated inspections may consume calls.
- Policy is fixed across applications.
- If any check finds a defect, use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.