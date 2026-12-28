# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the fixed review policy and profile attributes.

## Possible Strategies
1. Evaluate each check (A-F) against the supplier's profile attributes.
2. Inspect applicable checks and collect findings and evidence.
3. Submit a report with findings and decision based on the results.

## Retrieved Lessons
- Check C (Direct Settlement Documents) applies when `settlement_channel` is "direct".
- Check E (Data Processing Terms) applies when `data_access` is "personal".
- Check F (Onsite Staff Credentials) applies when `onsite_service` is "true".
- Checks A and B are always required, independent of attributes.
- Check D (Platform Payment Authorization) is not applicable when `settlement_channel` is "direct".

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity (applicant's name vs. credential).
2. **Check B**: Always required. Inspect account ownership (entity ID match).
3. **Check C**: Required when `settlement_channel` is "direct". Inspect direct settlement documents.
4. **Check D**: Not applicable when `settlement_channel` is "direct".
5. **Check E**: Required when `data_access` is "personal". Inspect data processing terms.
6. **Check F**: Required when `onsite_service` is "true". Inspect onsite staff credentials.

## Cautions
- Always verify findings for consistency.
- Do not assume attributes not explicitly provided in the profile.
- Check each attribute's relation to the check's conditions.
- If any check returns a defective material, use `request_changes`.

Current observations and environment feedback always override this skill.