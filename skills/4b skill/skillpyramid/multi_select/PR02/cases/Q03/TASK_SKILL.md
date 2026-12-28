# Supplier Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier application checks (A-F) based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute dependencies from retrieved skills.
2. Inspect each applicable check to determine findings and evidence.
3. Submit a report with findings and decision based on inspection results.

## Retrieved Lessons
- **Check B (Account ownership)**: Required when `supplier_tier` is `premium` (applies here).
- **Check E (Data processing terms)**: Required when `data_access` is `personal` (applies here).
- **Check F (Onsite staff credentials)**: Required when `onsite_service` is `true` (applies here).
- **Check D (Platform payment authorization)**: Required when `settlement_channel` is `platform` (applies here).
- **Check A (Entity identity)**: Always required (applies here).
- **Check C (Direct settlement documents)**: Not applicable (region is domestic, channel is platform).

## Execution Checklist
1. **Check A**: Always required. Inspect entity identity (applicant name vs. credential).
2. **Check B**: Required for `supplier_tier: premium`. Inspect account ownership.
3. **Check D**: Required for `settlement_channel: platform`. Inspect platform authorization.
4. **Check E**: Required for `data_access: personal`. Inspect data processing terms.
5. **Check F**: Required for `onsite_service: true`. Inspect onsite staff credentials.

## Cautions
- Ensure checks are based on exactly two attributes.
- Avoid redundant inspections.
- Verify findings against material evidence.
- If any finding is defective (e.g., mismatch, invalid), use `request_changes`.
- Unresolved checks (e.g., Check C) are not included if not applicable.