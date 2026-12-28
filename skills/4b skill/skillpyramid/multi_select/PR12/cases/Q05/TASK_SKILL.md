# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and public attributes.

## Possible Strategies
1. **Identify applicable checks** based on the supplier's profile attributes.
2. **Inspect each applicable check** using the `inspect` tool.
3. **Compile findings** and evidence from the inspections.
4. **Submit a report** with findings and a decision (approve or request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)** is always required.
- **Check B (Account Ownership)** is required if `onsite_service` is true.
- **Check F (Onsite Staff Credentials)** is required if `onsite_service` is true.
- **Check E (Data Processing Terms)** is not required if `data_access` is 'none'.
- **Checks C and D** are not required if `settlement_channel` is 'direct'.

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Required if `onsite_service` is true. Inspect account ownership.
3. **Check F**: Required if `onsite_service` is true. Inspect onsite staff credentials.
4. **Check E**: Not required if `data_access` is 'none'.
5. **Check C/D**: Not required if `settlement_channel` is 'direct'.

## Cautions
- Do not assume checks are required based on attribute names. Verify applicability through policy rules.
- Complete all applicable checks even if defects are found.
- Use `request_changes` if any check returns a defective finding.

Current observations and environment feedback always override this skill.