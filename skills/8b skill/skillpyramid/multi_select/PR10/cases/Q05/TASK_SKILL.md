# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by inspecting checks based on attribute combinations and submitting a report with findings and decision.

## Possible Strategies
1. Inspect checks based on attribute combinations:
   - Check B (Account ownership) if supplier_tier is premium
   - Check C (Direct settlement documents) if settlement_channel is direct
   - Check F (Onsite staff credentials) if onsite_service is true

2. Use the inspect tool to gather findings and evidence IDs for applicable checks
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- From multi-select-pr10-r09: Check C applies when settlement_channel is direct
- From multi-select-pr10-r11: Check B applies when supplier_tier is premium
- From multi-select-pr10-r13: Check F applies when onsite_service is true
- From multi-select-pr10-r07: Inspect checks based on attribute values

## Execution Checklist
1. **Check B (Account ownership)**:
   - Inspect with `application_id=P1` and `check_id=B`
   - Verify if account owner's entity ID matches applicant's
   - Expected finding: `consistent` or `account_owner_mismatch`

2. **Check C (Direct settlement documents)**:
   - Inspect with `application_id=P1` and `check_id=C`
   - Validate document number, issuer verification, and validity
   - Expected finding: `consistent` or `direct_settlement_material_invalid`

3. **Check F (Onsite staff credentials)**:
   - Inspect with `application_id=P1` and `check_id=F`
   - Confirm staff member's employer and credential validity
   - Expected finding: `consistent` or `onsite_qualification_invalid`

4. **Submit Report**:
   - After inspecting all applicable checks
   - Include findings and evidence IDs from inspections
   - Decision: `approve` if all findings are consistent, `request_changes` otherwise

## Cautions
- Ensure all applicable checks are inspected even if defects are found
- Stay within tool_call_budget (12 calls)
- Verify attribute dependencies for each check
- Use correct application_id (P1) for all inspections
- Handle defective materials by inspecting them again if needed

Current observations and environment feedback always override this skill.