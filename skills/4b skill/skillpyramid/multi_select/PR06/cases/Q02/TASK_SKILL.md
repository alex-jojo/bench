# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform a supplier application review based on public attributes and submit a report with findings and decisions.

## Possible Strategies
1. Inspect checks based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. Apply checks as per derived rules from retrieved skills.
3. Submit findings with evidence IDs and decision (approve/request_changes).

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required, regardless of attributes.
- **Check B (Account Ownership)**: Applies if `supplier_tier = "premium"` (inferred from trajectory).
- **Check C (Direct Settlement Documents)**: Applies if `settlement_channel = "direct"`.
- **Check D (Platform Payment Authorization)**: Applies if `settlement_channel = "platform"` (not applicable here).
- **Check E (Data Processing Terms)**: Applies if `data_access = "personal"` (not applicable here).
- **Check F (Onsite Staff Credentials)**: Applies if `onsite_service = true` (not applicable here).

## Execution Checklist
1. **Inspect Check A**: Always required. Verify entity identity consistency.
2. **Inspect Check B**: Required if `supplier_tier = "premium"`. Verify account ownership consistency.
3. **Inspect Check C**: Required if `settlement_channel = "direct"`. Verify direct settlement documents.
4. **Inspect Check D**: Not applicable (settlement_channel is "direct").
5. **Inspect Check E**: Not applicable (data_access is "anonymous").
6. **Inspect Check F**: Not applicable (onsite_service is false).

## Cautions
- Always complete all checks even if defects are found.
- Use `request_changes` if any check is defective.
- Current observations and environment feedback always override this skill.