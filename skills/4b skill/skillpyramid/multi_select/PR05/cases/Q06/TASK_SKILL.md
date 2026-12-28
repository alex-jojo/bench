# Supplier Application Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Determine which checks (A-F) apply according to the fixed review policy.

## Possible Strategies
1. **Analyze each check's dependency on public attributes**:
   - Check A: Always required (no attribute dependency).
   - Check B: Required when `supplier_tier` is "premium" (not applicable here).
   - Check C: Required when `settlement_channel` is "direct" (not applicable here).
   - Check D: Required when `settlement_channel` is "platform" (applicable here).
   - Check E: Required when `data_access` is "personal" (not applicable here).
   - Check F: Required when `onsite_service` is "true" (not applicable here).

2. **Apply policy rules**:
   - Each check depends on at most two public attributes.
   - Check A is always required regardless of attributes.
   - Check D is required when `settlement_channel` is "platform".

## Retrieved Lessons
- **multi-select-pr05-r11**: Check D is required when `settlement_channel` is "platform".
- **multi-select-pr05-r17**: Check A is always required, while Check D is required when `settlement_channel` is "platform".
- **multi-select-pr05-r10**: Check C and F are tied to specific attributes (settlement_channel and onsite_service), respectively.

## Execution Checklist
1. **Inspect Check A (Entity Identity)**:
   - **Action**: `inspect("P1", "A")`
   - **Check**: Always required. Verify applicant's name matches the credential.

2. **Inspect Check D (Platform Payment Authorization)**:
   - **Action**: `inspect("P1", "D")`
   - **Check**: Required when `settlement_channel` is "platform". Verify authorizing entity and signature.

3. **Submit Report**:
   - **Action**: `submit_report("P1", {checks: [A, D], decision: "approve"})`
   - **Decision**: "approve" if all applicable checks are consistent. "request_changes" if any check is defective.

## Cautions
- **Check B**: Not required here as `supplier_tier` is "standard".
- **Check C**: Not required as `settlement_channel` is "platform", not "direct".
- **Check E**: Not required as `data_access` is "none".
- **Check F**: Not required as `onsite_service` is "false".
- **Always verify** findings from inspections, even if defects are found. Complete all applicable checks before submission.