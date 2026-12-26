# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet data processing to deliver original postings with required metadata fields (period, store, source account, signed amount) as `source_rows`.

## Possible Strategies
1. Expand store group to unlock `source_rows` (critical prerequisite)
2. Verify `source_rows` meets deliverable requirements
3. Publish when criteria are satisfied

## Retrieved Lessons
- **dependency-r07-r20**: Store expansion is required to generate `source_rows` output for deliverables needing original postings
- **dependency-r07-r05**: When deliverable is `source_rows`, avoid unnecessary mapping/aggregation steps
- **dependency-r07-r12**: Ensure `dictionary_attached` is available before indexing accounts (not needed here)

## Execution Checklist
1. [Inspect] Confirm `source_rows` is missing from available outputs
2. [Expand Store] Execute `expand_store` to generate `source_rows` (critical first step)
3. [Verify] Check if `source_rows` contains one original posting per row with required metadata
4. [Publish] Submit worksheet using `publish` when deliverable is satisfied

## Cautions
- Avoid redundant expansions (e.g., `expand_account`/`expand_period`) that consume work units
- Do not apply `map_lines` or `aggregate` unless deliverable requires `mapped_rows` or `store_totals`
- Monitor work units: `expand_store` costs 1 work unit, `publish` costs 0

Current observations and environment feedback always override this skill.