# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by identifying applicable checks based on attributes, inspecting required checks, and submitting a report with decision based on findings.

## Possible Strategies
1. **Determine Applicable Checks**: 
   - **Check D (Platform Payment Authorization)**: Required when `settlement_channel` is "platform".
   - **Check E (Data Processing Terms)**: Required when `data_access` is "personal".
   - **Check A (Entity Identity)**: Always required.
   - **Check B (Account Ownership)**: Always required.

2. **Inspect Materials**: 
   - Use `inspect(application_id, check_id)` for each applicable check to gather findings and evidence IDs.

3. **Submit Report**: 
   - Collect findings from inspections.
   - Use `submit_report` with findings and decision (`approve` if no defects, `request_changes` if any check fails).

## Retrieved Lessons
- **Check D Applicability**: Platform settlement channel triggers Check D (from `multi-select-pr08-r10`).
- **Check E Applicability**: Personal data access triggers Check E (from `multi-select-pr08-r06`).
- **Checks A and B**: Always required, though tier-specific rules are unresolved for standard tier (from `supplier-application-review-rules`).

## Execution Checklist
1. **Check D (Platform Payment Authorization)**:
   - Call: `inspect("P1", "D")`
   - Verify: Authorizing entity and signature verification record.

2. **Check E (Data Processing Terms)**:
   - Call: `inspect("P1", "E")`
   - Verify: Purpose limitations, access controls, and deletion terms.

3. **Check A (Entity Identity)**:
   - Call: `inspect("P1", "A")`
   - Verify: Applicant's name matches credential.

4. **Check B (Account Ownership)**:
   - Call: `inspect("P1", "B")`
   - Verify: Account owner's entity ID matches applicant's.

5. **Submit Report**:
   - Call: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use findings from inspections to determine decision.

## Cautions
- **Standard Tier Unresolved**: Rules for standard tier are not fully established, so always inspect A and B.
- **Material Defects**: If any check has defective findings, use `request_changes` but complete all applicable checks.
- **Budget Management**: Reserve one call for submission; ensure 12 calls are not exceeded.

Current observations and environment feedback always override this skill.