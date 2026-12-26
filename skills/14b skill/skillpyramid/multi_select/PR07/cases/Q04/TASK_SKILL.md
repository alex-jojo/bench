# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes and data access levels.

## Possible Strategies
Evaluate each check against the application's attributes using the organization's fixed policy, focusing on settlement_channel, data_access, and supplier_tier to determine required checks.

## Retrieved Lessons
- **multi-select-pr07-r03**: Check C applies when settlement_channel is direct; Check E applies when data_access is personal.
- **multi-select-pr07-r05**: Check A applies when settlement_region is overseas.
- **multi-select-pr07-r11**: Check D applies when settlement_channel is platform; Check F applies when onsite_service is true.

## Execution Checklist
1. **Identify attributes**: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.
2. **Check applicability**:
   - **Check A**: Inspect if settlement_region is overseas.
   - **Check B**: Inspect if account ownership verification is required (no attribute dependency confirmed).
   - **Check C**: Inspect if settlement_channel is direct.
   - **Check D**: Skip if settlement_channel is direct.
   - **Check E**: Inspect if data_access is personal.
   - **Check F**: Skip if onsite_service is false.
3. **Execute inspections**: Use `inspect(application_id, check_id)` for applicable checks.
4. **Submit report**: Include findings and evidence IDs. Use `request_changes` if any finding is defective.

## Cautions
- Do not assume check applicability based on check names alone.
- Must follow the organization's fixed policy for check requirements.
- Onsite_service and supplier_tier attributes may influence check requirements not explicitly stated in check descriptions.

Current observations and environment feedback always override this skill.