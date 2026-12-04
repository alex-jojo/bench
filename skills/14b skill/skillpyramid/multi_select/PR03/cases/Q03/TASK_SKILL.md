# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-driven conditional checks (A-F) and submit a structured report with findings and decisions.

## Possible Strategies
1. **Identify applicable checks** using public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. **Inspect each applicable check** using `inspect(application_id, check_id)`.
3. **Compile findings** and evidence IDs from inspections.
4. **Submit report** with approve or request_changes decision based on material consistency.

## Retrieved Lessons
- **supplier-review-policy-framework**: Hierarchical framework for attribute-driven conditional checks.
- **multi-select-pr03-r13**: Check A applies when supplier_tier is premium; Check B applies when settlement_channel is platform; Check E applies when data_access is personal or anonymous; Check F applies when onsite_service is true.
- **multi-select-pr03-r05**: Check B and E are required when data_access is personal; Check D is required when settlement_channel is platform; Check F is required when onsite_service is true.
- **multi-select-pr03-r04**: Check C applies when settlement_channel is direct; Check D applies when settlement_channel is platform; Check E applies when data_access is personal; Check F applies when onsite_service is true.

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - Check A: If supplier_tier is premium (current: premium).
   - Check B: If settlement_channel is platform (current: platform).
   - Check D: If settlement_channel is platform (current: platform).
   - Check E: If data_access is personal (current: personal).
   - Check F: If onsite_service is true (current: true).
2. **Inspect each applicable check** using `inspect(application_id, check_id)`.
3. **Collect findings** and evidence IDs from each inspection.
4. **Submit report** with all applicable checks and decision logic:
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`, `data_terms_missing`).
   - Use `approve` if all findings are consistent.

## Cautions
- **Check A applicability**: Unclear dependency on attributes beyond supplier_tier. Inspect if supplier_tier is premium.
- **Check B and E**: Both apply when data_access is personal, but may require additional validation.
- **Check D**: Required when settlement_channel is platform, but no evidence for other channels.
- **Check F**: Required when onsite_service is true, but no evidence for false cases.
- **Budget constraint**: Use 12 calls efficiently (inspect each applicable check once, then submit).

Current observations and environment feedback always override this skill.