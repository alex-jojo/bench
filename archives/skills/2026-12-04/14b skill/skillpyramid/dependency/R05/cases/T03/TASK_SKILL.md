# Reporting Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping-and-group-expansion to deliver `mapped_rows` by unlocking source data and applying line mapping.

## Possible Strategies
1. Expand store group to unlock `source_rows` (prerequisite for mapping)
2. Apply `map_lines` to assign reporting lines to postings
3. Validate `mapped_rows` exists and publish

## Retrieved Lessons
- Workflow from dependency-r05-r10 confirms `expand_store` unlocks `source_rows` needed for `map_lines`
- dependency-r05-r05 shows `map_lines` directly produces required `mapped_rows` output
- expansion-tool-selection-for-output-materialization confirms `expand_store` is the correct tool for unlocking `source_rows`

## Execution Checklist
1. Verify `source_rows` is missing from available outputs
2. Apply `expand_store` to materialize `source_rows`
3. Confirm `source_rows` now appears in available outputs
4. Apply `map_lines` to generate `mapped_rows`
5. Inspect worksheet to confirm `mapped_rows` exists
6. Use `publish` to submit deliverable when `mapped_rows` is available

## Cautions
- `expand_store` consumes 1 work unit and 1 call - avoid redundant expansions
- `map_lines` requires `source_rows` to be accessible (verify after `expand_store`)
- Do not apply `aggregate` or `load_dictionary` unless explicitly required by deliverable
- If `source_rows` already exists in starting_stock, skip `expand_store`

Current observations and environment feedback always override this skill.