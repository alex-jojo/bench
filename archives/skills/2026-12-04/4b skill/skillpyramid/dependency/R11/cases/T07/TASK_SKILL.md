# Map Lines to Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the `map_lines` tool after loading the account dictionary, indexing accounts, and expanding period groups. The final output is `mapped_rows`.

## Possible Strategies
1. **Load the account dictionary** to attach the supplier's account definitions.
2. **Index accounts** to create an account index linking source accounts to supplier record keys.
3. **Expand the period group** to materialize `period_expanded` if missing.
4. **Apply `map_lines`** to assign reporting lines to original postings.
5. **Publish** the worksheet when `mapped_rows` is successfully generated.

## Retrieved Lessons
- **`load_dictionary` is essential** for mapping lines, as confirmed by trajectory R06.
- **`index_accounts` must precede `map_lines`** to generate `account_index`, as shown in trajectory R05.
- **`expand_period` is required** to produce `period_expanded` when it is missing, as demonstrated in trajectory R10.
- **`publish` is valid only when `mapped_rows` is present**, as validated in trajectory R05.

## Execution Checklist
1. **Check if `dictionary_attached` is available**. If not, apply `load_dictionary`.
2. **Verify `account_index` exists**. If not, apply `index_accounts`.
3. **Confirm `period_expanded` is present**. If missing, expand the period group using `expand_period`.
4. **Apply `map_lines`** to assign reporting lines to source accounts.
5. **Publish** the worksheet when `mapped_rows` is generated and no prerequisites are missing.

## Cautions
- **Avoid reapplying `map_lines`** after it has been used, as it voids the candidate.
- **Ensure `dictionary_attached` is loaded** before indexing accounts.
- **Do not apply `expand_account` or `expand_store`** if they are unnecessary for this task.
- **Check for missing prerequisites** (e.g., `source_rows`) before proceeding, as their absence voids the candidate.

Current observations and environment feedback always override this skill.