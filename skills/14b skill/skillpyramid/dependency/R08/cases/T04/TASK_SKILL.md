# Store Close Aggregation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet-aggregation outputs by expanding groups, mapping lines, and aggregating by period/store/reporting line

## Possible Strategies
1. Expand period/account/store groups to expose source data
2. Load dictionary and index accounts to prepare for mapping
3. Map source rows to reporting lines
4. Aggregate by period, store, and reporting line
5. Verify store_totals meets delivery requirements

## Retrieved Lessons
- **Group Expansion Enables Source Rows**: Expanding period, account, and store groups (via `expand_period`, `expand_account`, `expand_store`) unlocks `source_rows` required for mapping and aggregation (dependency-r08-r08).
- **Mapping Requires Dictionary**: `load_dictionary` must precede `map_lines` to ensure account mappings are defined (dependency-r08-r17).
- **Aggregation Depends on Mapping**: `aggregate` requires `mapped_rows` as input to generate `store_totals` (data-preparation-workflow).

## Execution Checklist
1. **Expand Groups**:
   - Apply `expand_period`, `expand_account`, and `expand_store` to unlock `source_rows` (required for mapping).
   - Verify `source_rows` appears in available_outputs.

2. **Prepare Dictionary and Index**:
   - Use `load_dictionary` to attach the account dictionary (required for `map_lines`).
   - Use `index_accounts` to build the batch index linking source accounts to supplier keys.

3. **Map Source Rows**:
   - Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.

4. **Aggregate Totals**:
   - Use `aggregate` with grouping keys `period`, `store`, and `reporting_line` to generate `store_totals`.

5. **Publish**:
   - Confirm `store_totals` is present in available_outputs.
   - Call `publish` to submit the worksheet.

## Cautions
- **Avoid Redundant Expansions**: Do not re-expand groups if `source_rows` is already available.
- **Verify Work Units**: Ensure sufficient work_units remain for all steps (7 required in this case).
- **Complete Grouping Keys**: Aggregation must include `period`, `store`, and `reporting_line` to meet deliverable requirements.
- **Check Prerequisites**: `load_dictionary` and `index_accounts` must succeed before `map_lines`.

Current observations and environment feedback always override this skill.