# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-data-mapping: Deliver original postings with reporting lines assigned to each source account, preserving year-end adjustment batch entries.

## Possible Strategies
1. Confirm source_rows availability via worksheet inspection
2. Expand account group if source_rows are missing
3. Apply map_lines to assign reporting lines using pre-indexed accounts and attached dictionary
4. Publish when mapped_rows is available

## Retrieved Lessons
- From **dependency-r09-r06**: When account_index and dictionary_attached are already present, skip index_accounts and load_dictionary steps
- From **group-expansion-for-key-materialization**: Use expand_account to materialize account group if source_rows are missing
- From **dependency-r09-r10**: If account_index is in starting_stock, skip index_accounts (confirmed in this case)

## Execution Checklist
1. [Inspect worksheet] Verify availability of source_rows in available_outputs
2. [If missing] Apply expand_account to unlock source_rows (costs 1 work unit)
3. Apply map_lines to assign reporting lines (costs 1 work unit)
4. Confirm mapped_rows is present in available_outputs
5. Execute publish to complete the work order (costs 0 work units)

## Cautions
- Avoid redundant expansions: Only expand_account if source_rows are explicitly missing
- Work unit budget: Ensure at least 2 work units remain for mapping operations
- Dictionary validation: Confirm dictionary_attached is present before mapping (already in starting_stock)
- Preservation requirement: The mapping operation must maintain year-end adjustment entries with equal signed amounts

Current observations and environment feedback always override this skill.