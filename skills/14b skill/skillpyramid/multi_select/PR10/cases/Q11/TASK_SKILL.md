# Supplier Application Review Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce a fixed supplier application review policy by evaluating checks against the supplier's attributes.

## Possible Strategies
1. Map each check (A-F) to its relevant attributes using the policy.
2. For each check, determine if it applies based on the supplier's profile.
3. Execute applicable checks using inspect().
4. Compile findings and submit report with decision.

## Retrieved Lessons
- Check applicability depends on specific attribute combinations (e.g., data_access for E, settlement_channel for C).
- Must use exactly 12 tool calls including submission.
- Report must contain only applicable checks with their findings and evidence IDs.

## Execution Checklist
1. Use supplier attributes to determine applicable checks:
   - **Check A**: Applicable if `data_access` is not `none` (current: `anonymous` → **apply**)
   - **Check B**: Applicable if `data_access` is not `none` (current: `anonymous` → **apply**)
   - **Check C**: Applicable if `settlement_channel` is `direct` (current: `direct` → **apply**)
   - **Check D**: Applicable if `settlement_channel` is `platform` (current: `direct` → **skip**)
   - **Check E**: Applicable if `data_access` is `personal` or `anonymous` (current: `anonymous` → **apply**)
   - **Check F**: Applicable if `onsite_service` is `true` (current: `false` → **skip**)
2. For each applicable check (A, B, C, E):
   - Call `inspect(application_id, check_id)`
   - Record finding and evidence_id from response
3. Submit report with:
   - All applicable checks (A, B, C, E) and their findings/evidence
   - Decision: `approve` if all findings are `consistent`, else `request_changes`

## Cautions
- Never assume check applicability based on check name alone.
- Must use exactly 12 tool calls (including submission).
- Report must only include checks that were actually inspected in this episode.
- Current observations and environment feedback always override this skill.