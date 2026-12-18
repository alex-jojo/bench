# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine applicable checks for supplier applications based on attribute values, inspect required checks, compile findings, and submit a decision using inspection results.

## Possible Strategies
1. Always execute Check A (Entity Identity) first as a mandatory prerequisite.
2. Inspect conditional checks based on attribute values:
   - Check C (Direct Settlement Documents) if settlement_channel is direct
   - Check E (Data Processing Terms) if data_access is not none
3. Collect findings and evidence IDs from all applicable checks
4. Submit report with findings and decision (approve/request_changes)

## Retrieved Lessons
- From multi-select-pr03-r17: Check A is always required first, conditional checks depend on settlement_channel, data_access, and onsite_service
- From multi-select-pr03-r19: Check E applies when data_access is not none, Check C applies for direct settlement
- From multi-select-pr03-r12: Check A must precede all other checks, conditional checks have specific attribute requirements

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect application_id=P1, check_id=A  
   - Verify applicant name matches credential (required for all applications)

2. **Check C (Direct Settlement Documents)**  
   - Inspect application_id=P1, check_id=C  
   - Validate document number, issuer verification, and validity for direct settlement

3. **Check E (Data Processing Terms)**  
   - Inspect application_id=P1, check_id=E  
   - Confirm purpose limitations, access controls, and deletion terms are present (required for anonymous data access)

4. **Submit Report**  
   - Compile findings from A, C, and E  
   - Use `request_changes` if any check has defective findings, otherwise `approve`

## Cautions
- Always execute Check A first regardless of other attributes
- Check C is required for direct settlement channels
- Check E is required for non-none data access levels
- Do not skip checks even if defects are found
- Ensure all inspections complete before submission
- Budget limits apply to tool calls

Current observations and environment feedback always override this skill.