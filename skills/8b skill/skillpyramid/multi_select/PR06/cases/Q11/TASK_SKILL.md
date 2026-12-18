# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes and submitting findings. The goal is to identify which checks apply, inspect them, and decide to approve or request changes.

## Possible Strategies
1. **Mandatory Checks**: Always inspect Check A (Entity Identity) and Check B (Account Ownership) regardless of other attributes.
2. **Conditional Checks**: Inspect Check C (Direct Settlement Documents) if `settlement_channel` is `direct`.
3. **Unresolved Checks**: Inspect Check E (Data Processing Terms) if `data_access` is `personal` or if there is ambiguity in applicability rules.
4. **Submit Report**: Compile findings from all applicable checks and decide based on consistency.

## Retrieved Lessons
- **Check A (Entity Identity)**: Always required. Verify applicant's name matches credential.
- **Check B (Account Ownership)**: Always required. Compare applicant's entity ID with account owner's.
- **Check C (Direct Settlement Documents)**: Applicable if `settlement_channel` is `direct`. Verify document validity.
- **Check E (Data Processing Terms)**: Unresolved applicability. Inspect if `data_access` is `personal` or if rules are unclear.

## Execution Checklist
1. **Check A**: Use `inspect("P1", "A")` to verify entity identity. 
   - **Finding**: Consistent if applicant's name matches credential.
   - **Evidence ID**: From inspect result.
2. **Check B**: Use `inspect("P1", "B")` to verify account ownership.
   - **Finding**: Consistent if applicant's entity ID matches account owner's.
   - **Evidence ID**: From inspect result.
3. **Check C**: Use `inspect("P1", "C")` since `settlement_channel` is `direct`.
   - **Finding**: Consistent if documents are valid.
   - **Evidence ID**: From inspect result.
4. **Check E**: Inspect if `data_access` is `personal` (not applicable here) or if rules are unresolved.
5. **Submit Report**: After inspecting all applicable checks, use `submit_report("P1", {checks, decision})`.
   - **Decision**: `approve` if all findings are consistent; `request_changes` if any defect is found.

## Cautions
- **Policy Dependencies**: Checks depend on at most two attributes. Ensure checks are applied correctly based on these.
- **Unresolved Checks**: If Check E's applicability is unclear, inspect it regardless of attributes.
- **Defective Findings**: If any check has a defective finding (e.g., mismatch), use `request_changes`. Complete all applicable checks even after defects are found.

Current observations and environment feedback always override this skill.