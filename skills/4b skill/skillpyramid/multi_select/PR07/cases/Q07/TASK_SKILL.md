# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the current supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect each check (A-F) against the supplier's attributes to determine applicability.
2. Verify findings for each applicable check using the provided tools.
3. Submit a report with findings and evidence IDs, using "approve" or "request_changes" as the decision.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always applicable when `data_access` is "none" (applies here).
- **Check B (Account Ownership)**: Applicable when `supplier_tier` is "standard" and `data_access` is "none" (applies here).
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is "direct" (applies here).
- **Check E (Data Processing Terms)**: Applicable when `data_access` is "none" (applies here).
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is "true" (applies here).

## Execution Checklist
1. **Check A**: Inspect entity identity (data_access = "none").
2. **Check B**: Inspect account ownership (supplier_tier = "standard", data_access = "none").
3. **Check C**: Inspect direct settlement documents (settlement_channel = "direct").
4. **Check E**: Inspect data processing terms (data_access = "none").
5. **Check F**: Inspect onsite staff credentials (onsite_service = "true").

## Cautions
- Ensure checks are evaluated independently and in order, even if defects are found.
- Use the provided tool calls strictly.
- If any check finds a defect, submit "request_changes"; otherwise, approve.