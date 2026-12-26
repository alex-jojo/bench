# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service type.

## Possible Strategies
1. Identify applicable checks based on supplier profile attributes
2. Inspect each applicable check using the inspect tool
3. Compile findings and evidence IDs
4. Submit report with decision based on findings

## Retrieved Lessons
- Check C applies when settlement_channel is direct (multi-select-pr07-r03)
- Check F applies when onsite_service is true (multi-select-pr07-r17)
- Check B applies when supplier_tier is premium (multi-select-pr07-r17)
- Check E applies when data_access is personal (multi-select-pr07-r03)
- Check D applies when settlement_channel is platform (multi-select-pr07-r03)
- Check A/B applicability conditions remain unresolved (multi-select-pr07-r11)

## Execution Checklist
1. Identify current application attributes:
   - settlement_channel: direct
   - onsite_service: true
   - supplier_tier: premium
   - data_access: none

2. Apply checks based on attributes:
   - Check C (Direct settlement documents) - settlement_channel is direct
   - Check F (Onsite staff credentials) - onsite_service is true
   - Check B (Account ownership) - supplier_tier is premium

3. For each applicable check:
   - Call inspect(application_id, check_id)
   - Record finding and evidence_id from response

4. Submit report:
   - Include all applicable checks with their findings and evidence IDs
   - Use decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Do not assume checks apply based on check names alone
- Verify all applicable checks even if defects are found
- Current data does not confirm applicability rules for checks A and E in this configuration
- Always use the latest inspection results for report submission

Current observations and environment feedback always override this skill.