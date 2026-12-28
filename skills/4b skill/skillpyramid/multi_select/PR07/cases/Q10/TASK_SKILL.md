# Supplier Application Review Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Evaluate each check against the supplier's attributes** to determine applicability.
2. **Inspect applicable checks** using the `inspect` tool.
3. **Submit a report** with findings and evidence IDs, using `approve` if all checks are consistent or `request_changes` if any check is defective.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable (no attribute dependency identified in this case).
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "standard" (as per this case).
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "personal".
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is "true".

## Execution Checklist
1. **Check A**: Always apply. Verify entity identity consistency.
2. **Check B**: Apply if `supplier_tier` is "standard". Confirm account ownership match.
3. **Check C**: Apply if `settlement_channel` is "direct". Validate direct settlement documents.
4. **Check E**: Apply if `data_access` is "personal". Ensure data processing terms are present.
5. **Check F**: Apply if `onsite_service` is "true". Verify onsite staff credentials.

## Cautions
- Ensure checks are evaluated based on exact attribute values, not inferred assumptions.
- Use the `inspect` tool strictly for each applicable check.
- Complete all checks even if defects are found. Reserve one call for final submission.

Current observations and environment feedback always override this skill.