# Source Posting Register Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Materialize a structured source posting register (`source_rows`) containing period, store, source account, and signed amount details per row, using minimal processing calls.

## Possible Strategies
1. Expand store and period groups to unlock `source_rows` directly
2. Verify availability of required output through inspection
3. Publish immediately when deliverable criteria are met

## Retrieved Lessons
- **dependency-r11-r20**: Expanding store and period groups is sufficient to unlock `source_rows` without unnecessary mapping or aggregation
- **data-materialization-workflow**: Prioritize targeted expansion of groups explicitly required for the deliverable
- **dependency-r11-r05**: Avoid redundant operations like account expansion unless explicitly required by missing outputs

## Execution Checklist
1. Confirm starting stock contains `base_worksheet` and required output is `source_rows`
2. Expand store group using `expand_store` (if `store_expanded` is missing)
3. Expand period group using `expand_period` (if `period_expanded` is missing)
4. Use `inspect` to verify `source_rows` is now available in `available_outputs`
5. Publish using `publish` when `source_rows` meets deliverable requirements

## Cautions
- Do not perform `map_lines` or `aggregate` unless deliverable explicitly requires `mapped_rows` or `store_totals`
- Avoid expanding account groups unless `account_expanded` is explicitly missing and required
- Respect single-use processing constraints: never reuse operations already performed by supplier
- Verify work units suffice for required operations (minimum 2 units for store/period expansion)

Current observations and environment feedback always override this skill.