# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate check applicability using attribute combinations, inspect relevant checks, compile findings, and submit decision based on results.

## Possible Strategies
1. **Identify Applicable Checks**: 
   - Always execute Checks A (Entity Identity) and B (Account Ownership) 
   - Inspect Check C (Direct Settlement Documents) if `settlement_channel` is `direct`
   - Inspect Check E (Data Processing Terms) if `data_access` is `personal`
   - Inspect Check F (Onsite Staff Credentials) if `onsite_service` is `true`

2. **Execute Inspections**:
   - Use `inspect` for each applicable check in any order
   - Prioritize checks with clear attribute dependencies (C, E, F)
   - Reserve final call for `submit_report`

3. **Submit Report**:
   - Include findings from all inspected checks
   - Use `request_changes` if any finding is defective
   - Complete all checks even after defects are found

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required (from multi-select-pr06-r18)
- **Check B (Account Ownership)**: Always required (from multi-select-pr06-r15)
- **Check C (Direct Settlement Documents)**: Applicable when `settlement_channel` is `direct` (from multi-select-pr06-r03)
- **Check E (Data Processing Terms)**: Applicable when `data_access` is `personal` (from multi-select-pr06-r18)
- **Check F (Onsite Staff Credentials)**: Applicable when `onsite_service` is `true` (from multi-select-pr06-r06)

## Execution Checklist
1. **Check A**: `inspect("P1", "A")` - Verify entity identity
2. **Check B**: `inspect("P1", "B")` - Verify account ownership
3. **Check C**: `inspect("P1", "C")` - Validate direct settlement documents
4. **Check E**: `inspect("P1", "E")` - Confirm data processing terms
5. **Check F**: `inspect("P1", "F")` - Verify onsite staff credentials
6. **submit_report**: Final call to submit findings and decision

## Cautions
- Always execute Checks A and B first
- Attribute dependencies may change between applications
- Reserve final call for `submit_report`
- Handle defective findings with `request_changes` even if other checks pass
- Do not inspect irrelevant checks to conserve budget

Current observations and environment feedback always override this skill.