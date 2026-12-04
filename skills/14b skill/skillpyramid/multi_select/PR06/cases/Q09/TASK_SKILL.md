# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review and report submission based on predefined checks and public attributes.

## Possible Strategies
1. Map each check to its attribute triggers using observed patterns.
2. Inspect checks with confirmed attribute dependencies first.
3. Use provisional rules for unresolved checks.
4. Submit report with findings and evidence.

## Retrieved Lessons
- Check C applies when `settlement_channel` is "direct".
- Check E applies when `data_access` is "personal".
- Check F applies when `onsite_service` is "true".
- Check D likely applies when `settlement_channel` is "platform".
- Check A and B applicability remains unresolved but were applied in some cases.

## Execution Checklist
1. **Identify public attributes**:
   - `settlement_region`: domestic
   - `settlement_channel`: platform
   - `data_access`: personal
   - `onsite_service`: false
   - `supplier_tier`: standard

2. **Trigger checks**:
   - **Check D**: `settlement_channel` is "platform" → inspect
   - **Check E**: `data_access` is "personal" → inspect
   - **Check A**: Provisional rule (always required) → inspect
   - **Check B**: No clear dependency, but applied in some cases → inspect
   - **Check C**: `settlement_channel` is "platform" → skip
   - **Check F**: `onsite_service` is false → skip

3. **Inspect checks**:
   - Use `inspect(application_id, check_id)` for each applicable check.

4. **Compile findings**:
   - Use findings and evidence IDs from inspections.
   - If any finding is defective, use `request_changes`.

5. **Submit report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `submit_report(application_id, report)`.

## Cautions
- Rules for Check A and B are provisional and require further validation.
- Ensure checks are evaluated strictly based on attributes, not material content.
- Always complete all applicable checks even if a defect is found.

Current observations and environment feedback always override this skill.