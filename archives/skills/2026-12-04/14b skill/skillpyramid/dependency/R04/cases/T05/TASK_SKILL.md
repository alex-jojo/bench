# Reporting-Line Mapping for Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding account and period groups, loading reference data, and mapping reporting lines to source postings.

## Possible Strategies
1. Expand account and period groups to unlock source data
2. Load account dictionary for reference mapping
3. Index accounts to link postings to supplier records
4. Apply mapping to assign reporting lines
5. Verify deliverable completeness before publication

## Retrieved Lessons
- From *expand-group-for-output-materialization*: Group expansion is required for account/period data access
- From *dependency-r04-r06*: Dictionary loading and account indexing enable valid reporting line mapping
- From *dependency-r04-r05*: Period expansion and dictionary loading are prerequisites for successful mapping

## Execution Checklist
1. Check available outputs: If `account_expanded` or `period_expanded` are missing, expand them using `expand_account` and `expand_period` respectively
2. Ensure `dictionary_attached` exists by applying `load_dictionary`
3. Verify `account_index` is present (apply `index_accounts` if missing)
4. Apply `map_lines` to assign reporting lines to source postings
5. Confirm `mapped_rows` appears in available_outputs
6. Use `publish` when deliverable requirements are satisfied

## Cautions
- Do not reuse operations already performed by the supplier
- Verify all prerequisites (dictionary, expansions, indexes) before applying `map_lines`
- Monitor work_units (5 available) and remaining_calls (7) to avoid resource exhaustion
- If `source_rows` is missing, ensure `expand_period` has been executed

Current observations and environment feedback always override this skill.