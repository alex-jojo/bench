# Supplier Application Review Based on Conditional Attribute Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of six supplier application checks (A-F) are required based on combinations of five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## Possible Strategies
1. **Identify attributes** from the application (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
2. **Select applicable checks** based on attribute conditions:
   - Check C if settlement_channel = direct
   - Check E if data_access = anonymous or personal
   - Check B if supplier_tier = premium
   - Check A if data_access = personal (provisional)
   - Check F if onsite_service = true
   - Check D if settlement_channel = platform
3. **Inspect all applicable checks** using the inspection tool.
4. **Submit report** with findings and evidence IDs. Use `approve` if all applicable checks are consistent; use `request_changes` if any defective findings are present.

## Retrieved Lessons
- **supplier-application-review-policy-attribute-based**: Each check depends on at most two attributes. Checks are independent and may be inspected in any order.
- **multi-select-pr05-r02**: Check B is likely required when supplier_tier = premium. Check C is required when settlement_channel = direct. Check E is required when data_access = personal or anonymous.
- **multi-select-pr05-r03**: Check C is required when settlement_channel = direct. Check E is required when data_access = personal or anonymous. Check B is likely required when supplier_tier = premium.
- **multi-select-pr05-r01**: Check D is required when settlement_channel = platform. Check F is required when onsite_service = true.
- **multi-select-pr05-r05**: Check A and B applicability is unresolved but may be required in some cases.

## Execution Checklist
1. **Identify attributes**:
   - settlement_region: domestic
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: premium

2. **Determine applicable checks**:
   - **Check C**: settlement_channel = direct → inspect
   - **Check E**: data_access = anonymous → inspect
   - **Check B**: supplier_tier = premium → inspect
   - **Check A**: data_access = anonymous → not applicable (only personal in retrieved examples)
   - **Check D**: settlement_channel = direct → not applicable
   - **Check F**: onsite_service = false → not applicable

3. **Inspect checks**:
   - Call `inspect(application_id, "C")` for direct settlement documents.
   - Call `inspect(application_id, "E")` for data processing terms.
   - Call `inspect(application_id, "B")` for account ownership.

4. **Compile findings**:
   - Use findings and evidence IDs from inspections.
   - If any finding is defective (e.g., `direct_settlement_material_invalid`, `account_owner_mismatch`, `data_terms_missing`), use `request_changes`.

5. **Submit report**:
   - Call `submit_report(application_id, report)` with findings and decision.

## Cautions
- **Check A**: Applicability is unresolved; do not assume it applies for data_access = anonymous.
- **Check B**: Provisional rule based on supplier_tier = premium; confirm with additional data if needed.
- **Check D and F**: Not applicable in this case due to settlement_channel = direct and onsite_service = false.
- **Budget Constraints**: Use 12 calls wisely; prioritize checks with confirmed conditions (C, E, B) before uncertain ones.
- **Defective Material**: Always use `request_changes` if any applicable finding is defective.

Current observations and environment feedback always override this skill.