# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on public attributes and inspection findings.

## Possible Strategies
1. Map checks to applicable attributes using policy rules from retrieved skills
2. Execute inspections for each applicable check
3. Compile findings and evidence IDs from inspections
4. Determine approval status based on findings
5. Submit final report with all applicable checks

## Retrieved Lessons
- **multi-select-pr10-r16** establishes that:
  - Check A applies when `data_access` is not `none`
  - Check B applies when `data_access` is not `none`
  - Check C applies when `settlement_channel` is `direct`
  - Check E applies when `data_access` is `personal`
  - Check F applies when `onsite_service` is `true`
- **multi-select-pr10-r02** indicates:
  - Check A and B may be required for `premium` tier but not for `standard` tier
  - Check C does not apply when `settlement_channel` is `direct`
- **multi-select-pr10-r10** confirms:
  - Check C applies when `settlement_channel` is `direct`
  - Check D does not apply when `settlement_channel` is `direct`
  - Check E applies when `data_access` is `personal`
  - Check F applies when `onsite_service` is `true`

## Execution Checklist
1. **Identify attributes** from current application:
   - `settlement_region`: domestic
   - `settlement_channel`: direct
   - `data_access`: personal
   - `onsite_service`: true
   - `supplier_tier`: standard

2. **Select applicable checks** based on attribute rules:
   - **Check A**: `data_access` is `personal` → applicable
   - **Check B**: `data_access` is `personal` → applicable
   - **Check C**: `settlement_channel` is `direct` → applicable
   - **Check D**: `settlement_channel` is `direct` → inapplicable
   - **Check E**: `data_access` is `personal` → applicable
   - **Check F**: `onsite_service` is `true` → applicable

3. **Inspect each applicable check** using `inspect(application_id, check_id)`:
   - Inspect A, B, C, E, F in any order
   - Record `finding` and `evidence_id` for each

4. **Submit report** using `submit_report`:
   - Include all applicable checks with their findings and evidence IDs
   - Decision: `approve` if all findings are `consistent`; `request_changes` if any finding is defective

## Cautions
- **Check A and B**: Conflicting evidence exists about their applicability for `standard` tier. Proceed based on `data_access` being `personal` as per r16.
- **Check C**: Some skills suggest inapplicability for `direct` channel, but r16 confirms applicability. Proceed with inspection.
- **Check D**: Not applicable due to `direct` channel.
- **Check E**: Confirmed applicable due to `personal` data access.
- **Check F**: Confirmed applicable due to `true` onsite service.
- **Budget constraint**: Ensure no more than 12 tool calls, reserving one for submission.

Current observations and environment feedback always override this skill.