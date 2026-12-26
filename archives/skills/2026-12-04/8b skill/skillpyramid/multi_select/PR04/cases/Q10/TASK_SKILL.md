# Supplier Application Review Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by inspecting checks based on attribute conditions and submitting a report with findings and decision.

## Possible Strategies
1. Always inspect Check A (Entity identity) as a prerequisite
2. Inspect Check E (Data processing terms) when data_access is personal
3. Inspect Check F (Onsite staff credentials) when onsite_service is true
4. Inspect Check C (Direct settlement documents) when settlement_channel is direct
5. Collect findings from all applicable checks
6. Submit report with approval or changes request based on findings

## Retrieved Lessons
- From multi-select-pr04-r07: Entity identity check (A) is always required, conditional checks depend on at most two attributes
- From multi-select-pr04-r12: Check A provides foundation for other checks, conditional checks require specific attribute combinations
- From multi-select-pr04-r20: Check C (Direct settlement documents) applies when settlement_channel is direct
- From multi-select-pr04-r06: Check E (Data processing terms) applies when data_access is not none
- From multi-select-pr04-r17: Onsite service (F) requires inspection when onsite_service is true

## Execution Checklist
1. [inspect] Check A (Entity identity) - Always required
   - Verify applicant's name matches credential
   - Use material handle M1

2. [inspect] Check E (Data processing terms) - data_access is personal
   - Verify purpose limitations, access controls, deletion terms
   - Use material handle M5

3. [inspect] Check F (Onsite staff credentials) - onsite_service is true
   - Verify staff employer and credential validity
   - Use material handle M6

4. [inspect] Check C (Direct settlement documents) - settlement_channel is direct
   - Validate document number, issuer verification, application date
   - Use material handle M3

5. [submit_report] Final submission
   - Include findings from all applicable checks
   - Use evidence IDs from inspections
   - Decision: approve if all findings are consistent, else request_changes

## Cautions
- Reserve final call for submission
- Handle defective material in any check with request_changes
- Ensure all checks are inspected before submission
- Check C applicability remains ambiguous and requires validation
- Do not inspect checks not indicated by attribute conditions

Current observations and environment feedback always override this skill.