# Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. Inspect each check (A-F) against the five attributes to determine applicability.
2. Use the five public attributes to decide which checks are required.
3. Submit a report with findings and decision based on the results.

## Retrieved Lessons
- **Check A**: Always applicable when `data_access` is anonymous or personal.
- **Check B**: Applicable when `data_access` is anonymous.
- **Check D**: Applicable when `settlement_channel` is platform.
- **Check E**: Applicable when `data_access` is anonymous.
- **Check F**: Applicable when `onsite_service` is true.

## Execution Checklist
1. **Check A (Entity Identity)**: Inspect if `data_access` is anonymous or personal. Apply if applicable.
2. **Check B (Account Ownership)**: Inspect if `data_access` is anonymous. Apply if applicable.
3. **Check D (Platform Payment Authorization)**: Inspect if `settlement_channel` is platform. Apply if applicable.
4. **Check E (Data Processing Terms)**: Inspect if `data_access` is anonymous. Apply if applicable.
5. **Check F (Onsite Staff Credentials)**: Inspect if `onsite_service` is true. Apply if applicable.

## Cautions
- Ensure checks are only performed if they depend on at most two attributes.
- Use available tools strictly as defined in the action space.
- If any check is defective, submit `request_changes`; otherwise, approve.