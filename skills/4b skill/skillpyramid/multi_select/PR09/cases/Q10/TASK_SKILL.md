# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six supplier review checks (A–F) apply to the current application based on its five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Attribute Mapping**: Map each check to the public attributes it depends on (at most two attributes per check).
2. **Condition Evaluation**: For each check, evaluate if the current application's attributes meet the required conditions.
3. **Inspection and Reporting**: Inspect applicable checks using the `inspect` tool, then submit a report with findings and evidence IDs.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Always applies when `settlement_channel = "direct"` (current case: applicable).
- **Check E (Data Processing Terms)**: Always applies when `data_access = "personal"` (current case: applicable).
- **Check F (Onsite Staff Credentials)**: Always applies when `onsite_service = true` (current case: applicable).
- **Check A (Entity Identity)**: Not applicable in this case (data_access = "personal", not "anonymous").
- **Check B (Account Ownership)**: Not applicable in this case (supplier_tier = "standard", not "premium").
- **Check D (Platform Payment Authorization)**: Not applicable in this case (settlement_channel = "direct", not "platform").

## Execution Checklist
1. **Check C**: Inspect using `inspect("P1", "C")` to verify direct settlement documents. 
   - **Condition**: `settlement_channel = "direct"` (met).
   - **Evidence**: Material handle `M3`.

2. **Check E**: Inspect using `inspect("P1", "E")` to verify data processing terms.
   - **Condition**: `data_access = "personal"` (met).
   - **Evidence**: Material handle `M5`.

3. **Check F**: Inspect using `inspect("P1", "F")` to verify onsite staff credentials.
   - **Condition**: `onsite_service = true` (met).
   - **Evidence**: Material handle `M6`.

4. **Submit Report**: After inspecting all applicable checks, use `submit_report("P1", {checks: [...], decision: "request_changes" or "approve"})`.

## Cautions
- **Check Defects**: If any check returns a defective finding (e.g., Check F's `onsite_qualification_invalid`), use `request_changes`.
- **Attribute Constraints**: Ensure checks depend on at most two attributes as per the fixed policy.
- **Uninspected Checks**: Do not skip checks unless their applicability is explicitly ruled out by attributes.

Current observations and environment feedback always override this skill.