# Supplier Check Conditionals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## Possible Strategies
1. Evaluate settlement_channel: 
   - If "direct", apply check C (direct settlement documents)
   - If "platform", apply check D (platform payment authorization)
2. Evaluate data_access: 
   - If "personal" or "anonymous", apply check E (data processing terms)
3. Evaluate onsite_service: 
   - If true, apply check F (onsite staff credentials)
4. Always apply checks A (entity identity) and B (account ownership) pending validation

## Retrieved Lessons
- From `conditional-supplier-check-application`: Checks C, E, and F are tied to attributes `settlement_channel`, `data_access`, and `onsite_service`, respectively. These checks are required when their respective attributes match observed values.
- From `multi-select-pr08-r19`: Checks A and B may depend on attributes not tested here (e.g., `supplier_tier` or `settlement_region`), or they may be always required.
- From `multi-select-pr08-r05`: Check C is required when `settlement_channel = direct`, Check E when `data_access = personal` or `anonymous`, and Check F when `onsite_service = true`.

## Execution Checklist
1. **Identify attributes** from the application:
   - `settlement_region`: domestic
   - `settlement_channel`: direct
   - `data_access`: anonymous
   - `onsite_service`: false
   - `supplier_tier`: premium

2. **Select applicable checks** based on the observed attributes:
   - **Check C** (Direct settlement documents): `settlement_channel = direct` → Apply
   - **Check E** (Data processing terms): `data_access = anonymous` → Apply
   - **Check A** (Entity identity) and **Check B** (Account ownership): Always apply pending validation
   - **Check D** (Platform payment authorization): `settlement_channel = direct` → Skip
   - **Check F** (Onsite staff credentials): `onsite_service = false` → Skip

3. **Inspect each applicable check** using `inspect(application_id, check_id)`:
   - For each check (A, B, C, E), call `inspect` and record findings and evidence IDs.

4. **Compile findings** with `evidence_id` from observations:
   - If any finding is defective (e.g., `onsite_qualification_invalid` for Check F), include in the report.

5. **Submit report** with `submit_report` using findings:
   - If all findings are consistent, set decision to `approve`.
   - If any finding is defective, set decision to `request_changes`.

## Cautions
- Ensure checks are evaluated independently, avoid assuming attribute relationships not explicitly defined.
- Check A and B may require further validation as their conditions are unresolved in some trajectories.
- Always maintain separate records for unresolved checks A/B until their conditions are clarified.

Current observations and environment feedback always override this skill.