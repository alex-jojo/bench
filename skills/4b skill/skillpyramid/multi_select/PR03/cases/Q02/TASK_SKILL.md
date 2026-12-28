# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications against predefined checks based on public attributes to determine applicability and submit a report with findings and decision.

## Possible Strategies
1. **Inspect checks** based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.
2. **Apply checks** where conditions are met (e.g., Check E for anonymous data_access).
3. **Submit a report** with findings and decision after inspecting all applicable checks.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required when `supplier_tier` is premium.
- **Check B (Account Ownership)**: Always required, but may show mismatches.
- **Check C (Direct Settlement Documents)**: Applicable if `settlement_channel` is direct and `data_access` is not none.
- **Check E (Data Processing Terms)**: Applicable if `data_access` is anonymous or personal.
- **Check F (Onsite Staff Credentials)**: Not applicable if `onsite_service` is false.

## Execution Checklist
1. **Inspect Check A**: Confirm entity identity matches (always required for premium tier).
2. **Inspect Check B**: Compare account owner entity ID with applicant (always required).
3. **Inspect Check C**: Validate direct settlement documents (applicable for direct channel and non-none data_access).
4. **Inspect Check E**: Verify data processing terms (applicable for anonymous data_access).
5. **Submit Report**: Include findings from all applicable checks. Use `approve` if all are consistent; `request_changes` if any defect is found.

## Cautions
- **Check D (Platform Payment Authorization)**: Not applicable in this case (settlement_channel is direct).
- **Check F (Onsite Staff Credentials)**: Not applicable (onsite_service is false).
- **Uninspected checks**: Ensure all applicable checks are inspected, even if defects are found.
- **Trajectory data**: Use observed conditions (e.g., data_access=anonymous, settlement_region=domestic) to determine applicability.

Current observations and environment feedback always override this skill.