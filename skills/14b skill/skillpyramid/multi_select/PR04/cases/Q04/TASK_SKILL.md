# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and tier attributes.

## Possible Strategies
1. Identify applicable checks based on settlement_channel, data_access, and supplier_tier attributes.
2. Execute inspect calls for each applicable check.
3. Compile findings and evidence from inspections.
4. Submit final report with decision based on material consistency.

## Retrieved Lessons
- **multi-select-pr04-r20**: Keywords match settlement, data access, and tier attributes. Check C applies when settlement_channel is direct and settlement_region is overseas. Check E applies when data_access is not "none".
- **multi-select-pr04-r02**: Emphasis on direct settlement and personal data access. Check C applies when settlement_channel is direct and settlement_region is overseas.
- **multi-select-pr04-r17**: Focus on data access and settlement channel attributes. Check C applies when settlement_channel is direct. Check E applies when data_access is not "none".

## Execution Checklist
1. **Identify Applicable Checks**:
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel == "direct"` **and** `settlement_region == "overseas"`.
   - **Check E (Data processing terms)**: Apply if `data_access` is "personal".
   - **Check A (Entity identity)**: Apply unconditionally (tentative; requires more data).
   - **Check B (Account ownership)**: Apply if `supplier_tier == "premium"` (tentative; not confirmed for "standard").
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel == "platform"` (not applicable here).
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service == true` (not applicable here).

2. **Inspect Checks**:
   - Use `inspect(application_id, check_id)` for each applicable check.
   - Collect findings and evidence IDs from each inspection.

3. **Submit Report**:
   - Include all applicable checks with their findings and evidence IDs.
   - Use `submit_report(application_id, report)` with decision "approve" if all findings are consistent, otherwise "request_changes".

## Cautions
- Do not assume checks apply based on check names alone.
- Verify attribute dependencies for each check.
- Ensure all applicable checks are inspected even if defects are found.
- Check B may only apply to "premium" tier; untested for "standard".
- Check A's applicability is uncertain; requires further validation.

Current observations and environment feedback always override this skill.