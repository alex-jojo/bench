# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications using inspection checks and attribute-based policy evaluation to determine approval status.

## Possible Strategies
1. Map each check (A-F) to relevant attributes from the supplier profile
2. Use inspection tool calls to evaluate each applicable check
3. Aggregate findings and evidence from inspections
4. Make final decision based on presence of defects

## Retrieved Lessons
- Attribute-based check applicability requires explicit inspection, not assumption (multi-select-pr02-r06)
- Platform settlement channels require specific authorization checks (multi-select-pr02-r07)
- Personal data access requires verification of data processing terms (multi-select-pr02-r19)

## Execution Checklist
1. For each check (A-F):
   a. Determine if check is applicable based on supplier attributes
   b. Call inspect(application_id, check_id) to get finding and evidence_id
   c. Record finding (consistent/defective) and evidence_id

2. After all applicable checks:
   a. If any finding is defective, set decision to request_changes
   b. If all findings are consistent, set decision to approve

3. Call submit_report with:
   - All applicable checks with their findings and evidence_ids
   - Final decision (approve/request_changes)

## Cautions
- Never assume check applicability without inspection
- Always complete all applicable checks even with defects
- Use only findings from current episode's inspections
- Respect the 12-call budget limit

Current observations and environment feedback always override this skill.