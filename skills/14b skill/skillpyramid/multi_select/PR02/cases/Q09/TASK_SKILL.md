# Supplier Application Review Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement, data access, and service attributes.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from historical trajectories.
2. Inspect each applicable check using the `inspect` function.
3. Compile findings and evidence IDs.
4. Submit report with decision based on findings.

## Retrieved Lessons
- **multi-select-pr02-r13**: Check D applies when `settlement_channel == "platform"`. Check E applies when `data_access == "personal"`.
- **multi-select-pr02-r06**: Check B applies when `data_access != "none"`. Check F applies when `onsite_service == true`.
- **multi-select-pr02-r19**: Check D applies when `settlement_channel == "platform"`. Check B applies when `data_access == "none"` and `onsite_service == false`.
- **multi-select-pr02-r03**: Check E applies when `data_access != "none"`. Check F applies when `onsite_service == true`.
- **multi-select-pr02-r09**: Check B applies when `settlement_channel == "platform"` and `onsite_service == true`.

## Execution Checklist
1. **Identify attributes**: 
   - `settlement_channel: platform`
   - `data_access: personal`
   - `onsite_service: false`
   - `supplier_tier: standard`
   - `settlement_region: domestic`

2. **Select applicable checks**:
   - **Check D (Platform payment authorization)**: `settlement_channel == "platform"` → Applicable.
   - **Check E (Data processing terms)**: `data_access == "personal"` → Applicable.
   - **Check B (Account ownership)**: `data_access != "none"` → Applicable (per r06).
   - **Check C (Direct settlement documents)**: `settlement_channel != "direct"` → Not applicable.
   - **Check A (Entity identity)**: No clear rule for `supplier_tier == "standard"` → Not applicable.
   - **Check F (Onsite staff credentials)**: `onsite_service == false` → Not applicable.

3. **Inspect checks**:
   - Call `inspect("P1", "D")` for Check D.
   - Call `inspect("P1", "E")` for Check E.
   - Call `inspect("P1", "B")` for Check B.

4. **Submit report**:
   - Include findings and evidence IDs from applicable checks.
   - If any finding is defective (e.g., `platform_authorization_invalid`), set decision to `request_changes`.
   - Otherwise, set decision to `approve`.

## Cautions
- **Attribute dependencies**: Do not assume check applicability based on check names; strictly follow attribute-based rules.
- **Conflicting rules**: Some checks (e.g., Check B) have conflicting applicability conditions across trajectories. Use the most recent or most specific rule.
- **Material validity**: A defective material (e.g., invalid certificate) may still earn a reward of **1** if the check applies.
- **Unresolved checks**: Do not assume inapplicability for untested checks (e.g., Check A for `supplier_tier == "standard"`).

Current observations and environment feedback always override this skill.