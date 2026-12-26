# Supplier Application Check Policy (Attribute-Based)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of six supplier application checks (A-F) are required based on combinations of five public attributes: settlement_channel, data_access, onsite_service, supplier_tier, and settlement_region.

## Possible Strategies
1. Use attribute-based conditional checks to determine required inspections
2. Execute inspections in parallel where possible
3. Submit report with findings and evidence IDs from this episode

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Framework for attribute-based conditional checks
- **multi-select-pr05-r02**: Data access (personal) triggers Check A and E; premium tier triggers Check B
- **multi-select-pr05-r03**: Onsite_service (true) triggers Check F; settlement_channel (platform) triggers Check D
- **multi-select-pr05-r18**: Data_access ≠ none triggers Check A; settlement_channel = platform triggers Check D

## Execution Checklist
1. **Identify attributes** from application profile:
   - settlement_channel: platform
   - data_access: personal
   - onsite_service: true
   - supplier_tier: premium
   - settlement_region: domestic

2. **Select applicable checks** based on attributes:
   - **Check A**: Required (data_access = personal)
   - **Check B**: Required (supplier_tier = premium)
   - **Check D**: Required (settlement_channel = platform)
   - **Check E**: Required (data_access = personal)
   - **Check F**: Required (onsite_service = true)
   - **Check C**: Not required (settlement_channel ≠ direct)

3. **Execute inspections** using `inspect(application_id, check_id)`:
   - For each applicable check (A, B, D, E, F)
   - Store findings and evidence IDs from each inspection

4. **Submit report** using `submit_report(application_id, report)`:
   - Include all applicable checks with findings and evidence IDs
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any finding is defective

## Cautions
- Must strictly follow the 12-call budget limit
- Must not assume material validity based on attribute values alone
- Must use exact check IDs and finding enums from the tool definitions
- Check A and B applicability may require additional validation beyond current evidence
- Always complete all applicable checks even if a defect is found

Current observations and environment feedback always override this skill.