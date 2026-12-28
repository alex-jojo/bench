# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications to identify applicable checks (A-F) based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Submit findings and evidence IDs for all applicable checks.

## Possible Strategies
1. **Check C (Direct Settlement Documents)**: Apply if `settlement_channel = "direct"` and `data_access ≠ "none"`.
2. **Check E (Data Processing Terms)**: Apply if `data_access ∈ ["anonymous", "personal"]`.
3. **Check A (Entity Identity)**: Apply if `supplier_tier = "premium"`.
4. **Check B (Account Ownership)**: Apply if `supplier_tier = "premium"`.
5. **Check F (Onsite Staff Credentials)**: Apply if `onsite_service = true`.
6. **Check D (Platform Payment Authorization)**: Apply if `settlement_channel = "platform"`.

## Retrieved Lessons
- **Check C**: Applicable when `settlement_channel = "direct"` and `data_access ≠ "none"` (current case: applicable).
- **Check E**: Applicable when `data_access = "personal"` (current case: applicable).
- **Check A and B**: Not applicable when `supplier_tier = "standard"` (current case: not applicable).
- **Check F**: Not applicable when `onsite_service = false` (current case: not applicable).
- **Check D**: Not applicable when `settlement_channel = "direct"` (current case: not applicable).

## Execution Checklist
1. **Inspect Check C**: Verify direct settlement documents (document number, issuer verification, validity).
2. **Inspect Check E**: Confirm data processing terms (purpose limitations, access controls, deletion terms).
3. **Submit Report**: Include findings for applicable checks (C and E) with evidence IDs.

## Cautions
- Only include checks explicitly applicable based on public attributes.
- Complete all applicable checks even if defects are found.
- Use `request_changes` if any finding is defective; otherwise, use `approve`.
- Uninspected checks (e.g., A, B, D, F) are not labeled and require further evidence.