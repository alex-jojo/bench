# Supplier Application Review Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a report with findings and decision.

## Possible Strategies
1. **Attribute Evaluation**: 
   - Analyze the five public attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium).
   - Apply checks based on attribute pairs as per the fixed policy.

2. **Check Selection**:
   - **Check A (Entity Identity)**: Always required.
   - **Check B (Account Ownership)**: Applicable if `settlement_region == "domestic"`.
   - **Check D (Platform Payment Authorization)**: Applicable if `settlement_channel == "platform"`.
   - **Check E (Data Processing Terms)**: Applicable if `data_access == "personal"`.
   - **Check F (Onsite Staff Credentials)**: Applicable if `onsite_service == true`.

3. **Inspection Execution**:
   - For each applicable check, perform `inspect(application_id, check_id)`.
   - Collect findings and evidence IDs from successful inspections.

4. **Report Submission**:
   - Use `submit_report` with all applicable checks, their findings, and evidence IDs.
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.

## Retrieved Lessons
- **Check A**: Always required (from framework and historical data).
- **Check B**: Applicable when `settlement_region == "domestic"` (from R07 and R09).
- **Check D**: Applicable when `settlement_channel == "platform"` (from R01 and R07).
- **Check E**: Applicable when `data_access == "personal"` (from R01 and R03).
- **Check F**: Applicable when `onsite_service == true` (from R01 and R03).

## Execution Checklist
1. **Inspect Check A**: 
   - Call: `inspect("P1", "A")`
   - Evidence ID: "M1"
2. **Inspect Check B**: 
   - Call: `inspect("P1", "B")`
   - Evidence ID: "M2"
3. **Inspect Check D**: 
   - Call: `inspect("P1", "D")`
   - Evidence ID: "M4"
4. **Inspect Check E**: 
   - Call: `inspect("P1", "E")`
   - Evidence ID: "M5"
5. **Inspect Check F**: 
   - Call: `inspect("P1", "F")`
   - Evidence ID: "M6"
6. **Submit Report**:
   - Call: `submit_report("P1", {"checks": [{"check_id": "A", "finding": "consistent", "evidence_id": "M1"}, {"check_id": "B", "finding": "consistent", "evidence_id": "M2"}, {"check_id": "D", "finding": "consistent", "evidence_id": "M4"}, {"check_id": "E", "finding": "consistent", "evidence_id": "M5"}, {"check_id": "F", "finding": "consistent", "evidence_id": "M6"}], "decision": "approve"})`

## Cautions
- **Defective Findings**: Continue inspecting all applicable checks even after finding defects.
- **Attribute Interactions**: Ensure checks are applied based on the correct attribute combinations.
- **Fixed Policy**: Follow the fixed policy rules across all applications without modification.

Current observations and environment feedback always override this skill.