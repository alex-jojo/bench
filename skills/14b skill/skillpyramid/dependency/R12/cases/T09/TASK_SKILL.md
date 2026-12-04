# Source Posting Register Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data preparation for worksheet publication requiring original postings with period, store, source account, and signed amount metadata

## Possible Strategies
1. Expand store and period groups to unlock source_rows (per dependency-r12-r20)
2. Verify source_rows availability without unnecessary mapping/aggregation
3. Publish when source_rows meets deliverable requirements

## Retrieved Lessons
- From *dependency-r12-r20*: Expanding store and period groups directly enables source_rows for publication without requiring mapping or aggregation
- From *group-expansion-for-output-unlocking*: Specific group expansions (store/period) are required to unlock required outputs
- From *dependency-r12-r08*: Multiple group expansions may be needed but store/period appear sufficient for this deliverable

## Execution Checklist
1. Check available_outputs for existing source_rows (via inspect if needed)
2. If missing, apply expand_store then expand_period to unlock source_rows
3. Verify source_rows appears in available_outputs
4. Confirm no conflicting operations (map_lines, aggregate) have been applied
5. Use publish when source_rows meets deliverable requirements

## Cautions
- Avoid applying map_lines or aggregate as they replace source_rows with mapped_rows/store_totals
- Ensure store and period expansions are done in correct order if dependencies exist
- Monitor work units (max 3) and calls (max 5) to avoid resource exhaustion
- If source_rows remains missing after expansions, consider account group expansion as fallback

Current observations and environment feedback always override this skill.