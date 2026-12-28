# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Identify applicable checks and submit findings with a decision.

## Possible Strategies
1. **Check Applicability**: Use attribute-based rules to determine which checks (A-F) apply.
2. **Inspect Checks**: Use `inspect` for applicable checks to gather findings and evidence.
3. **Submit Report**: Compile findings and decide to approve or request changes.

## Retrieved Lessons
- **Check A (Entity Identity)**: Applies when `data_access == "none"` (current profile: applicable).
- **Check B (Account Ownership)**: Applies when `onsite_service == true` (current profile: applicable).
- **Check C (Direct Settlement Documents)**: Applies when `settlement_channel == "direct"` (current profile: applicable).
- **Check F (Onsite Staff Credentials)**: Applies when `onsite_service == true` (current profile: applicable).
- **Check E (Data Processing Terms)**: Not applicable (data_access is "none").
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel is "direct", not "platform").

## Execution Checklist
1. **Check A**: Inspect if `data_access == "none"`. Current profile: applicable.
2. **Check B**: Inspect if `onsite_service == true`. Current profile: applicable.
3. **Check C**: Inspect if `settlement_channel == "direct"`. Current profile: applicable.
4. **Check F**: Inspect if `onsite_service == true`. Current profile: applicable.
5. **Check E/D**: Not applicable based on current attributes.

## Cautions
- Only apply checks based on the five public attributes and their combinations.
- Complete all applicable checks even if defects are found.
- Use `request_changes` if any check shows a mismatch.