# Supplier Application Review Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using attribute-based check selection and submit findings according to fixed organizational policy

## Possible Strategies
1. Identify checks applicable based on settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier attributes
2. Execute inspect calls for each applicable check using the provided application_id
3. Compile findings and submit report with decision based on findings

## Retrieved Lessons
- multi-select-pr05-r19: Check applicability depends on specific attribute combinations (e.g., direct settlement channel + overseas region triggers check C)
- multi-select-pr05-r15: Report submission requires exact check_id, finding, and evidence_id from inspection results
- multi-select-pr05-r02: Data access level (none/anonymous/personal) determines applicability of data processing terms check
- multi-select-pr05-r11: Onsite_service true triggers onsite staff credentials verification

## Execution Checklist
1. Use settlement_channel and settlement_region to determine applicability of direct settlement documents check (C)
2. Use onsite_service to determine applicability of onsite staff credentials check (F)
3. For each applicable check:
   a. Call inspect(application_id, check_id)
   b. Record finding and evidence_id from inspection results
4. Submit report with:
   a. All applicable checks with their findings and evidence_ids
   b. Decision: approve if all findings are consistent, request_changes if any finding is defective

## Cautions
- Never assume check applicability based on check name; strictly follow attribute-based evaluation
- Complete all applicable checks even if material defects are found
- Use only the inspection results from this episode for the report
- Ensure no duplicate or extra checks are included in the report

Current observations and environment feedback always override this skill.