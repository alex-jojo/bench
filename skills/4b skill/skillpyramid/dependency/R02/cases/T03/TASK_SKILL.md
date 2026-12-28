# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each original posting to generate `mapped_rows`, ensuring compliance with the required deliverable and available tools.

## Possible Strategies
1. Expand account and period groups to materialize grouping metadata.
2. Load the account dictionary to enable mapping logic.
3. Index accounts to create a batch index for mapping.
4. Apply `map_lines` to assign reporting lines.
5. Publish the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **dependency-r02-r10**: `map_lines` requires `account_expanded`, `account_index`, and `period_expanded` to produce `mapped_rows`.
- **group-hierarchy-initialization**: Group expansions (account, period, store) are prerequisites for downstream tools like `map_lines`.
- **dependency-r02-r06**: `load_dictionary`, `index_accounts`, and `map_lines` must be applied in sequence to generate `mapped_rows`.

## Execution Checklist
1. **Check for missing prerequisites**:
   - If `account_expanded` is missing, apply `expand_account`.
   - If `period_expanded` is missing, apply `expand_period`.
   - If `dictionary_attached` is missing, apply `load_dictionary`.
   - If `account_index` is missing, apply `index_accounts`.

2. **Apply `map_lines`**:
   - Ensure `account_expanded`, `period_expanded`, and `dictionary_attached` are present.
   - Execute `map_lines` to generate `mapped_rows`.

3. **Publish**:
   - Confirm `mapped_rows` is available.
   - Execute `publish` to submit the worksheet for delivery.

## Cautions
- **Single-use processing**: Once a tool (e.g., `expand_account`) is applied, it cannot be reapplied after voiding.
- **Prerequisite validation**: Ensure all required outputs (`account_expanded`, `account_index`, `dictionary_attached`) are present before applying `map_lines`.
- **Environment feedback**: Current observations may override the skill’s steps; adapt if missing outputs or resource constraints arise.
- **Work unit limits**: Monitor remaining work units to avoid exceeding limits during tool applications.

Current observations and environment feedback always override this skill.