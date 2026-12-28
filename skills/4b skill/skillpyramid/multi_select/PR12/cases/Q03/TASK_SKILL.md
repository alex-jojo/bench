# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application using the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) to determine applicable checks and submit a report with findings and decision.

## Possible Strategies
1. Evaluate each check (A-F) against the five public attributes to determine applicability.
2. Inspect applicable checks using the `inspect` tool.
3. Collect findings and evidence IDs for all applicable checks.
4. Submit a report with findings and decision based on consistency or defects.

## Retrieved Lessons
- Check A (Entity Identity) is always required.
- Check B (Account Ownership) is required if `supplier_tier` is "premium".
- Check D (Platform Payment Authorization) is required if `settlement_channel` is "platform".
- Check E (Data Processing Terms) is required if `data_access` is "personal".
- Check F (Onsite Staff Credentials) is required if `onsite_service` is "true".
- Check C (Direct Settlement Documents) is not required if `settlement_channel` is "platform".

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity.
2. **Check B**: Required if `supplier_tier` is "premium". Inspect account ownership.
3. **Check D**: Required if `settlement_channel` is "platform". Inspect platform payment authorization.
4. **Check E**: Required if `data_access` is "personal". Inspect data processing terms.
5. **Check F**: Required if `onsite_service` is "true". Inspect onsite staff credentials.
6. **Check C**: Not required if `settlement_channel` is "platform". Skip inspection.

## Cautions
- Ensure all applicable checks are inspected even if defects are found.
- Use the `submit_report` tool with findings and evidence IDs for applicable checks.
- If any check returns a defective finding (e.g., mismatch), use `request_changes`; otherwise, use `approve`.
- Current observations and environment feedback always override this skill.