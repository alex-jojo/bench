# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping in Work Orders: Assign reporting lines to source accounts to produce mapped_rows output

## Possible Strategies
Follow the structured workflow: 
1. Expand account groups to unlock source data
2. Attach dictionary for mapping reference
3. Execute mapping operation
4. Verify deliverable completeness before publication

## Retrieved Lessons
- From dependency-r01-r08: Expanding account groups is required to materialize source_rows when deliverables target original postings
- From dependency-r01-r05: When starting_stock includes account_index, the sequence load_dictionary → expand_account → map_lines produces mapped_rows efficiently
- From work-order-processing-abstract: Workflow validation requires checking available_outputs before executing operations to avoid redundant processing

## Execution Checklist
1. **Verify prerequisites** using `inspect` to confirm starting_stock contains base_worksheet and account_index
2. **Load account dictionary** with `load_dictionary` to prepare mapping references
3. **Expand account group** with `expand_account` to unlock source_rows (critical for mapping)
4. **Execute mapping** with `map_lines` to assign reporting lines to source_rows, producing mapped_rows
5. **Validate output** by checking if mapped_rows appears in available_outputs
6. **Publish** using `publish` when deliverable requirements are fully satisfied

## Cautions
- Do not execute `aggregate` or `expand_period` unless required by deliverable - they may consume work units unnecessarily
- Confirm source_rows are available before executing map_lines (use `inspect` if uncertain)
- Monitor remaining_calls (max 8) and work_units (max 6) to avoid order termination during execution
- If publication fails, check if intermediate steps (like expand_store or index_accounts) were mistakenly executed

Current observations and environment feedback always override this skill.