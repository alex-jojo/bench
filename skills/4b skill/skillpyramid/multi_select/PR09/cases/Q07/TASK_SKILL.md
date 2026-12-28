# Supplier Review Check Applicability and Report Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate a supplier application to determine which review checks (A–F) apply based on public attributes and submit a report with findings and decision.

## Possible Strategies
1. Inspect checks based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. Apply checks that depend on at most two attributes as per the fixed review policy.
3. Submit a report with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Always applies if `settlement_channel = "direct"` (current case: applies).
- **Check F (Onsite Staff Credentials)**: Always applies if `onsite_service = true` (current case: applies).
- **Checks A, B, D, E**: Not applicable in this case due to attribute mismatches.

## Execution Checklist
1. **Check C**: Inspect using `inspect("P1", "C")` to verify direct settlement documents. If invalid, find "direct_settlement_material_invalid".
2. **Check F**: Inspect using `inspect("P1", "F")` to verify onsite staff credentials. If invalid, find "onsite_qualification_invalid".
3. Submit report with findings from checks C and F.

## Cautions
- Only checks dependent on two attributes are applicable. Checks not tied to attributes (e.g., A, B, D, E) are not applied.
- Complete all applicable checks even if defects are found.
- Use `request_changes` if any check finds a defect (e.g., Check C's material invalidity).

Current observations and environment feedback always override this skill.