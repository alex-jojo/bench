# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying checks based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
2. **Check A (Entity Identity)**: Always required if `data_access` is "anonymous" (not applicable here).
3. **Check F (Onsite Staff Credentials)**: Required when `onsite_service` is true (not applicable here).
4. **Check B (Account Ownership)**: Required when `supplier_tier` is "premium" (not applicable here).
5. **Check E (Data Processing Terms)**: Required when `data_access` is "personal" (not applicable here).
6. **Check C (Direct Settlement Documents)**: Required when `settlement_channel` is "direct" (not applicable here).

## Retrieved Lessons
- **Check D**: Applicable when `settlement_channel` is "platform" (current case).
- **Check A**: Not applicable here due to `data_access` being "none".
- **Check F**: Not applicable here due to `onsite_service` being false.
- **Check B**: Not applicable here due to `supplier_tier` being "standard".
- **Check E**: Not applicable here due to `data_access` being "none".
- **Check C**: Not applicable here due to `settlement_channel` being "platform".

## Execution Checklist
1. **Check D**: Inspect platform payment authorization. 
   - **Applicability**: Yes (settlement_channel is "platform").
   - **Finding**: Consistent (authorizing entity and signature verified).
   - **Evidence ID**: M4.

## Cautions
- Only Check D applies based on current attributes.
- Ensure all checks are evaluated based on public attributes, not inferred from other factors.
- If any check finds a defect, submit `request_changes`.

Current observations and environment feedback always override this skill.