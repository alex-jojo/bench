# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Evaluate each check (A-F) against the five attributes to determine applicability.
2. Inspect applicable checks using the `inspect` tool.
3. Compile findings and evidence into a report.
4. Submit the report with a decision based on the findings.

## Retrieved Lessons
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct" (current case: applicable).
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "personal" (current case: applicable).
- **Check A (Entity Identity)**: Not applicable in this case (supplier_tier is "standard", not "premium").
- **Check B (Account Ownership)**: Not applicable in this case (no evidence of account ownership checks being required).
- **Check D (Platform Payment Authorization)**: Not applicable (settlement_channel is "direct", not "platform").
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is "false").

## Execution Checklist
1. **Check C**: Inspect `direct_settlement_material_invalid` using `inspect("C")`.
2. **Check E**: Inspect `data_terms_missing` using `inspect("E")`.
3. Submit the report with findings from checks C and E.

## Cautions
- Only include checks that are explicitly applicable based on the attributes.
- If any check returns a defective finding, use `request_changes`.
- Ensure all applicable checks are inspected even if defects are found.
- Use the `submit_report` tool with the correct findings and evidence IDs.

Current observations and environment feedback always override this skill.