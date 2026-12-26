# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on settlement attributes, data access, and service requirements.

## Possible Strategies
1. Identify checks based on public attributes (settlement_channel, onsite_service, data_access)
2. Execute inspections for each applicable check
3. Compile findings and evidence
4. Submit final report with decision

## Retrieved Lessons
- **multi-select-pr10-r02**: Settlement_channel determines Check C (direct) and Check D (platform) applicability
- **multi-select-pr10-r16**: Data_access determines Check E applicability (personal) and Check A/B (non-none)
- **multi-select-pr10-r07**: Onsite_service determines Check F applicability (true)
- **multi-select-pr10-r08**: Supplier_tier (premium) determines Check A/B applicability, but not standard

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - **Check D (Platform payment authorization)**: Required when `settlement_channel` is **platform**
   - **Check F (Onsite staff credentials)**: Required when `onsite_service` is **true**
   - **Check B (Account ownership)**: Not required when `data_access` is **none**
   - **Check A (Entity identity)**: Not required when `data_access` is **none**
   - **Check C (Direct settlement documents)**: Not required when `settlement_channel` is **platform**
   - **Check E (Data processing terms)**: Not required when `data_access` is **none**

2. **Inspect applicable checks** using `inspect(application_id, check_id)`:
   - For **Check D**: Verify platform payment authorization
   - For **Check F**: Verify onsite staff credentials

3. **Compile findings** from inspections:
   - Use returned `finding` and `evidence_id` for each check
   - Include only applicable checks in the report

4. **Submit report** using `submit_report`:
   - Decision: `approve` if all findings are `consistent`
   - Decision: `request_changes` if any finding is `defective`

## Cautions
- Do not assume check applicability based on check names alone
- Verify each check against the exact profile attributes
- Ensure all applicable checks are inspected even if material defects are found
- Single-episode observations may not confirm universal rules

Current observations and environment feedback always override this skill.