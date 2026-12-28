# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by identifying applicable checks based on public attributes and submit findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from retrieved skills.
2. Inspect each applicable check using the `inspect` tool.
3. Compile findings and submit a report with `approve` or `request_changes`.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (no attribute dependency).
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "standard".
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "anonymous".
- **Check D (Platform Payment Authorization)**: Not applicable when `settlement_channel` is "direct".
- **Check F (Onsite Staff Credentials)**: Not applicable when `onsite_service` is "false".

## Execution Checklist
1. **Check A**: Always inspect. Verify entity identity consistency.
2. **Check B**: Inspect if `supplier_tier` is "standard".
3. **Check C**: Inspect if `settlement_channel` is "direct".
4. **Check E**: Inspect if `data_access` is "anonymous".
5. **Check D**: Skip if `settlement_channel` is "direct".
6. **Check F**: Skip if `onsite_service` is "false".

## Cautions
- Only inspect checks explicitly tied to attributes.
- Use `request_changes` if any check finds a defect (e.g., mismatch).
- Complete all applicable checks even if defects are found.
- Submit report with findings and evidence IDs.

Current observations and environment feedback always override this skill.