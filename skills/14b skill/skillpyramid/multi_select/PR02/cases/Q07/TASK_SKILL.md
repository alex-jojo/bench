# Supplier Application Review with Attribute-Based Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier Application Review with Attribute-Based Check Applicability

## Possible Strategies
1. Map each check to its applicable attribute conditions based on retrieved skills
2. Inspect all checks determined as applicable through the current application profile
3. Compile findings and submit final report with approve/request_changes decision

## Retrieved Lessons
- **multi-select-pr02-r06**: Check F applies when onsite_service is true (confirmed in current application). Check B applies when data_access ≠ none (not applicable here). Check A applies when supplier_tier is premium (not applicable here).
- **multi-select-pr02-r13**: Check D applies when settlement_channel is platform (not applicable here). Check E applies when data_access is personal (not applicable here).
- **multi-select-pr02-r19**: Check C applies when settlement_channel is direct (current application has direct). Check D applies when settlement_channel is platform (not applicable here).
- **multi-select-pr02-r03**: Check C applies when settlement_channel is direct (current application has direct). Check F applies when onsite_service is true (current application has true).
- **multi-select-pr02-r04**: Check F applies when onsite_service is true (current application has true). Check C may apply when settlement_channel is direct (current application has direct).

## Execution Checklist
1. **Identify attributes** from the application profile: 
   - `settlement_region = domestic`
   - `settlement_channel = direct`
   - `data_access = none`
   - `onsite_service = true`
   - `supplier_tier = standard`

2. **Select applicable checks** based on rules:
   - **Check C (Direct settlement documents)**: Apply if `settlement_channel = direct` (current application matches).
   - **Check F (Onsite staff credentials)**: Apply if `onsite_service = true` (current application matches).
   - **Check A (Entity identity)**: Unresolved; no clear attribute dependency (current application has standard tier, not premium).
   - **Check B (Account ownership)**: Unresolved; only applies if `data_access ≠ none` (current application has none).
   - **Check D (Platform payment authorization)**: Apply if `settlement_channel = platform` (not applicable here).
   - **Check E (Data processing terms)**: Apply if `data_access = personal` (not applicable here).

3. **Inspect applicable checks** using `inspect(application_id, check_id)`:
   - Call `inspect("P1", "C")` for Check C.
   - Call `inspect("P1", "F")` for Check F.

4. **Submit report** with findings and evidence IDs using `submit_report`:
   - If any finding is defective (e.g., `direct_settlement_material_invalid` or `onsite_qualification_invalid`), set decision to `request_changes`.
   - If all findings are consistent, set decision to `approve`.

## Cautions
- **Do not assume check applicability** based on check name matching attributes (e.g., Check C for direct settlement).
- **Must follow fixed policy** that checks are Boolean functions of attributes, not request content.
- **Must inspect all applicable checks** even if material defects are found.
- **Conflicting rules** exist for Check C (some skills suggest it applies for direct, others for platform). Use the most supported rule based on current application profile.
- **Unresolved checks** (A, B, D, E) should be deferred unless new evidence emerges.

Current observations and environment feedback always override this skill.