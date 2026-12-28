# Map Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the existing account index and dictionary, while preserving year-end adjustment entries in the worksheet.

## Possible Strategies
1. **Prerequisite Check**: Confirm that `account_index` and `dictionary_attached` are available (already provided in starting_stock).
2. **Direct Mapping**: Apply `map_lines` to generate `mapped_rows` without requiring intermediate expansions (e.g., `expand_account`, `expand_period`).
3. **Output Validation**: Ensure `mapped_rows` includes all source accounts, including year-end adjustments, without grouping or aggregation.
4. **Publication**: Submit the worksheet via `publish` once `mapped_rows` meets deliverable criteria.

## Retrieved Lessons
- **dependency-r09-r10**: Mapping requires `expand_period` before `load_dictionary`, but `dictionary_attached` is already available. Skip expansions if pre-structured data is present.
- **dependency-r09-r06**: Batch processing constraints require minimizing calls. Use `map_lines` directly instead of intermediate steps.
- **dependency-r09-r18**: `account_expanded` is not required for this deliverable; focus on `mapped_rows`.

## Execution Checklist
1. **Verify Prerequisites**: Confirm `account_index` and `dictionary_attached` are present (already available in starting_stock).
2. **Apply `map_lines`**: 
   - Command: `map_lines`
   - Output: `mapped_rows` (required deliverable)
   - Ensure no irreversible operations (e.g., `aggregate`, `expand_account`) are applied.
3. **Check Output**: Confirm `mapped_rows` includes all source accounts, including year-end adjustments, without grouping.
4. **Publish**: 
   - Command: `publish`
   - Validate `task_success: true` and `work_order_ended: true`.

## Cautions
- **Avoid Reprocessing**: Do not reapply `map_lines` to already mapped rows to prevent candidate voiding.
- **Preserve Adjustments**: Ensure year-end adjustments remain unaltered and not grouped with other entries.
- **Work Unit Management**: Monitor remaining work units (3 available) to avoid exceeding limits.
- **No Unnecessary Expansions**: Skip `expand_account`, `expand_period`, or `expand_store` unless explicitly required by the worksheet structure.

Current observations and environment feedback always override this skill.