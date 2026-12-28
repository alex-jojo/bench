# Prepare Source Postings for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet groups (account, period, store) and map lines to deliver original postings with period, store, source account, and signed amount metadata.

## Possible Strategies
1. **Expand Groups**: Materialize account, period, and store groups to access their expanded outputs.
2. **Map Lines**: Assign reporting lines to original postings to generate `mapped_rows` (which fulfill the target `source_rows`).
3. **Publish**: Submit the worksheet once all required outputs are materialized and no irreversible failures occur.

## Retrieved Lessons
- **Group Expansion**: Use `expand_account`, `expand_period`, and `expand_store` to materialize grouped data (dependency-r06-r03).
- **Mapping**: Apply `map_lines` after expansion to assign reporting lines and generate `mapped_rows` (dependency-r06-r10).
- **Publication**: Validate `source_rows` are present and meet criteria before publishing (dependency-r06-r20).

## Execution Checklist
1. **Expand Store**: Use `expand_store` to materialize store group (required for store metadata).
2. **Map Lines**: Apply `map_lines` to assign reporting lines, producing `mapped_rows` (target `source_rows`).
3. **Verify Output**: Confirm `mapped_rows` contain period, store, source account, and signed amount.
4. **Publish**: Submit worksheet via `publish` when all criteria are met.

## Cautions
- **Prerequisites**: Ensure `expand_store` is completed before `map_lines`.
- **Work Units**: Allocate work units efficiently to avoid irreversible failures.
- **Conflict Avoidance**: Avoid overlapping aggregations or reapplying expansions once performed.
- **Publication**: Only publish when `mapped_rows` (source_rows) are validated and no conflicts exist.

Current observations and environment feedback always override this skill.