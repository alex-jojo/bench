# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with applicable checks, findings, and evidence IDs. Determine which checks (A-F) apply based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Evaluate each check against the five public attributes** to determine applicability.
2. **Apply policy rules** from retrieved skills to identify required checks.
3. **Inspect all applicable checks** and submit findings, even if defects are found.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes.
- **Check B (Account Ownership)**: Always required, regardless of attributes (based on trajectory R14).
- **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct".
- **Check E (Data Processing Terms)**: Required when `data_access` is "personal" (not applicable here).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is "true" (not applicable here).

## Execution Checklist
1. **Check A**: Always required. Inspect and verify entity identity consistency.
2. **Check B**: Always required. Inspect and verify account ownership consistency.
3. **Check C**: Required because `settlement_channel` is "direct". Inspect direct settlement documents.
4. **Check D**: Not required because `settlement_channel` is "direct" (policy says it applies only when "platform").
5. **Check E**: Not required because `data_access` is "anonymous" (policy says it applies only when "personal").
6. **Check F**: Not required because `onsite_service` is "false" (policy says it applies only when "true").

## Cautions
- **Check B**: May be required regardless of attributes, but policy allows for conditional requirements.
- **Check C**: Always required when `settlement_channel` is "direct".
- **Check A**: Always required, but no attributes directly influence its applicability.
- **Unresolved Cases**: Some checks (e.g., Check D, E, F) may require further evidence if their applicability is unclear.
- **Policy Compliance**: Ensure all checks are evaluated independently and not skipped even if initial findings are defective.