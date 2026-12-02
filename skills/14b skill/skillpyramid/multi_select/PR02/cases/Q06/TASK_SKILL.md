# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of six supplier checks apply based on settlement attributes and data access, then submit findings with evidence

## Possible Strategies
1. Evaluate each check against the five public attributes using the organization's fixed policy
2. Use the inspect tool to check each applicable item
3. Compile findings and evidence IDs from inspections
4. Submit report with decision based on material consistency

## Retrieved Lessons
- supplier-review-check-applicability: Checks are Boolean functions of up to two attributes
- multi-select-pr02-r06: Standard tier with domestic settlement region and platform channel requires specific check evaluation
- multi-select-pr02-r04: Data access of 'none' affects applicability of data processing terms check

## Execution Checklist
1. For each check A-F, determine applicability based on:
   - Check A: Always required (entity identity verification)
   - Check B: Always required (account ownership verification)
   - Check C: Only applicable if settlement_channel is direct
   - Check D: Only applicable if settlement_channel is platform
   - Check E: Only applicable if data_access is not none
   - Check F: Only applicable if onsite_service is true

2. Use inspect(application_id, check_id) for each applicable check
3. Collect findings and evidence_ids from inspection results
4. If any finding is inconsistent, use request_changes decision
5. Submit report with all applicable checks exactly once

## Cautions
- Must complete all applicable checks even if defects are found
- Must use correct application_id (P1) in all calls
- Evidence_ids must match inspection results
- Report must not contain duplicate checks
- Budget allows 12 calls (including submission)
- Decision is approve only if all findings are consistent

Current observations and environment feedback always override this skill.