# Conditional Supplier Check Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review based on attribute-triggered checks with conditional execution

## Possible Strategies
1. Map checks to attributes using policy constraints (max 2 attributes per check)
2. Execute inspections for applicable checks in parallel
3. Aggregate findings to determine approval status

## Retrieved Lessons
- conditional-supplier-check-application: Attribute-based check triggering logic (settlement_channel → check C, data_access → check E, onsite_service → check F)
- multi-select-pr08-r18: Report submission workflow with evidence ID tracking
- multi-select-pr08-r19: Domestic settlement handling (check C validity verification)
- multi-select-pr08-r20: Data access validation (personal → check E requirements)

## Execution Checklist
1. Identify applicable checks based on attributes:
   - **Check A** (Entity identity): Always required (tentative) based on multi-select-pr08-r10
   - **Check B** (Account ownership): Required when data_access = personal (from multi-select-pr08-r18)
   - **Check C** (Direct settlement documents): Required when settlement_channel = direct
   - **Check D** (Platform payment authorization): Not applicable (settlement_channel = direct)
   - **Check E** (Data processing terms): Required when data_access = personal
   - **Check F** (Onsite staff credentials): Required when onsite_service = true

2. For each applicable check (A, B, C, E, F):
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id from inspection result

3. Compile report:
   - Include all applicable checks with their findings and evidence
   - Set decision to **approve** if all findings are `consistent`, else **request_changes**

4. Submit report using `submit_report` with complete checks array

## Cautions
- Never inspect checks not triggered by current attributes
- Verify evidence IDs match inspection results
- Use exact check IDs (A-F) and finding enums from tool definitions
- Respect 12-call budget limit with 1 reserved for submission
- Always include all applicable checks in report, even with defective findings

Current observations and environment feedback always override this skill.