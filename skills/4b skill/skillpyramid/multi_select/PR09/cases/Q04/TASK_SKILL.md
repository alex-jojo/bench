# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to determine which review checks (A–F) are applicable based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Map each check to relevant attributes based on the fixed review policy (checks depend on at most two attributes).
2. Validate applicability based on the current application's attribute values.
3. Inspect applicable checks and collect findings/evidence.
4. Submit a report with findings and decision.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel = "direct"` (current value: "direct").
- **Check E (Data Processing Terms)**: Applicable when `data_access = "personal"` (current value: "personal").
- **Check A (Entity Identity)**: Not applicable in this case (data_access = "personal", not "anonymous").
- **Check B (Account Ownership)**: Not applicable (supplier_tier = "standard", not "premium").
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel = "direct", not "platform").
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service = false).

## Execution Checklist
1. **Check C**: Inspect direct settlement documents (settlement_channel = "direct").
2. **Check E**: Inspect data processing terms (data_access = "personal").

## Cautions
- Ensure checks are only applied if they depend on the specified attributes.
- If any check reveals a defect (e.g., invalid document or missing terms), submit `request_changes`.
- Follow the fixed review policy strictly; checks must depend on at most two attributes.

Current observations and environment feedback always override this skill.