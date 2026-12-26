# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and tier attributes.

## Possible Strategies
1. Identify applicable checks based on settlement_channel, data_access, and supplier_tier attributes.
2. Use inspect tool for each applicable check.
3. Compile findings and submit report with decision.

## Retrieved Lessons
- **multi-select-pr03-r11**: Check C applies for direct settlement, Check E for personal data access, Check F for onsite service.
- **multi-select-pr03-r17**: Check B is tentatively always required, Check D for platform settlement, Check E for non-none data access.
- **multi-select-pr03-r18**: Check A and B may be always required, Check C for direct settlement, Check D for platform settlement, Check E for non-none data access.

## Execution Checklist
1. **Identify attributes** from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Select applicable checks**:
   - **Check B (Account ownership)**: Always required (tentatively).
   - **Check D (Platform payment authorization)**: If `settlement_channel == "platform"`.
   - **Check E (Data processing terms)**: If `data_access != "none"`.
   - **Check A (Entity identity)**: If `onsite_service == true` (tentatively).
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.
4. **Submit report** with findings and evidence IDs:
   - Use `submit_report(application_id, report)` with only applicable checks.
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective.

## Cautions
- Ensure checks are evaluated based on attributes, not assumptions.
- Verify evidence IDs match inspection results.
- Avoid duplicate checks.
- Some checks (A, B) may require further validation based on additional data.

Current observations and environment feedback always override this skill.