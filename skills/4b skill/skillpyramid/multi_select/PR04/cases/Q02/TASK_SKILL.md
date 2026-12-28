# Supplier Application Review Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Determine which checks (A–F) apply and submit findings with evidence IDs.

## Possible Strategies
1. **Check A (Entity Identity)**: Always required. Compare applicant's name with credential.
2. **Check B (Account Ownership)**: Required when settlement_region is domestic.
3. **Check C (Direct Settlement Documents)**: Required when settlement_channel is direct.
4. **Check E (Data Processing Terms)**: Required when data_access is anonymous.
5. **Check F (Onsite Staff Credentials)**: Not required when onsite_service is false.

## Retrieved Lessons
- **Check A**: Always required (multi-select-pr04-r16, multi-select-pr04-r19).
- **Check B**: Required when settlement_region is domestic (multi-select-pr04-r16, multi-select-pr04-r19).
- **Check C**: Required when settlement_channel is direct (multi-select-pr04-r16, multi-select-pr04-r19).
- **Check E**: Required when data_access is anonymous (multi-select-pr04-r16, multi-select-pr04-r19).
- **Check F**: Not required when onsite_service is false (multi-select-pr04-r16, multi-select-pr04-r19).

## Execution Checklist
1. **Check A**: Always required. Inspect to confirm entity identity consistency.
2. **Check B**: Required when settlement_region is domestic. Inspect to confirm account ownership consistency.
3. **Check C**: Required when settlement_channel is direct. Inspect to confirm direct settlement documents validity.
4. **Check E**: Required when data_access is anonymous. Inspect to confirm data processing terms presence.
5. **Check F**: Not required when onsite_service is false. Skip this check.

## Cautions
- Ensure checks are evaluated based on the five attributes, not external data.
- Avoid assumptions about missing attributes.
- If any check finds a defect (e.g., mismatch or missing terms), use `request_changes`. Otherwise, approve.

Current observations and environment feedback always override this skill.