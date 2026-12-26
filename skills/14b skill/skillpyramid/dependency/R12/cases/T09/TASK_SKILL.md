# Source Posting Registration Flow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data processing to deliver original postings with period, store, source account, and signed amount fields from a base worksheet

## Possible Strategies
1. Expand account, period, and store groups to unlock source_rows
2. Validate source_rows contain required fields (period, store, account, signed amount)
3. Publish worksheet when deliverable is complete

## Retrieved Lessons
- From **dependency-r12-r08**: Expanding account, store, and period groups is necessary to generate source_rows when they are initially missing
- From **structured-data-processing-workflow**: Expansions must be completed before mapping or aggregation steps
- From **dependency-r12-r20**: Store and period expansions are critical for source_rows availability, though account expansion may also be required

## Execution Checklist
1. **Expand Groups**: Apply `expand_account`, `expand_period`, and `expand_store` to unlock nested data structures (uses 3 work units)
2. **Verify Source Rows**: Use `inspect` to confirm `source_rows` are now available in `available_outputs`
3. **Publish**: Submit worksheet using `publish` when source_rows meet deliverable requirements (no work units required)

## Cautions
- Avoid reusing operations already performed by supplier (e.g., re-expanding already-unlocked groups)
- Ensure work_units ≥ 3 before attempting group expansions
- Verify group expansions are completed before assuming source_rows are available
- Do not apply `map_lines` or `aggregate` unless deliverable explicitly requires mapped_rows or store_totals

Current observations and environment feedback always override this skill.