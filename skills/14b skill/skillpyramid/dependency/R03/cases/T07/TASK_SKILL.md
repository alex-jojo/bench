# Reporting Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to generate `mapped_rows` by assigning reporting lines to source accounts, ensuring all prerequisites are met.

## Possible Strategies
1. Verify availability of `source_rows` (requires `expand_period` if missing)
2. Ensure `account_index` is generated via `index_accounts` if not already present
3. Apply `map_lines` to assign reporting lines
4. Publish once `mapped_rows` is available

## Retrieved Lessons
- From dependency-r03-r10: `expand_period` is required to unlock `source_rows` before mapping
- From dependency-r03-r05: `index_accounts` must precede `map_lines` to establish account linkage
- From data-preparation-mapping-workflow: Sequential tool application ensures dependency compliance
- From dependency-r03-r08: Expansions are prerequisites for source data availability

## Execution Checklist
1. [Check] Confirm `account_index` exists in available_outputs:
   - If missing, apply `index_accounts` (costs 1 work unit)
2. [Check] Confirm `source_rows` exists in available_outputs:
   - If missing, apply `expand_period` (costs 1 work unit)
3. Apply `map_lines` to generate `mapped_rows` (costs 1 work unit)
4. Verify `mapped_rows` is present in available_outputs
5. Apply `publish` to submit deliverable (costs 0 work units)

## Cautions
- Avoid redundant expansions of already available `account_expanded`/`store_expanded`
- Ensure work_units ≥ 3 (for index_accounts + expand_period + map_lines)
- Verify `source_rows` availability before mapping to prevent voiding the candidate
- Do not apply `aggregate` or `publish` before `mapped_rows` is generated

Current observations and environment feedback always override this skill.