# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required output `mapped_rows` for the "Reporting-line detail" task.

## Possible Strategies
1. **Load the account dictionary** to enable mapping of source accounts to supplier records.
2. **Expand account and period groups** to expose grouping keys needed for mapping.
3. **Apply `map_lines`** to assign reporting lines to source accounts.
4. **Publish** the worksheet when `mapped_rows` is successfully generated.

## Retrieved Lessons
- **load_dictionary** is critical to link accounts to supplier records (dependency-r04-r10).
- **expand_account** and **expand_period** are necessary to expose grouping keys for mapping (dependency-r04-r10).
- **map_lines** requires `dictionary_attached` and expanded account/period groups (dependency-r04-r10).

## Execution Checklist
1. **Check if `dictionary_attached` is present**: If not, call `load_dictionary` to attach the account dictionary.
2. **Expand the account group** using `expand_account` to expose account-level keys.
3. **Expand the period group** using `expand_period` to expose period-level keys.
4. **Apply `map_lines`** to assign reporting lines to source accounts, producing `mapped_rows`.
5. **Publish** the worksheet when `mapped_rows` is present and the worksheet meets the deliverable criteria.

## Cautions
- Ensure the account dictionary is explicitly attached before mapping.
- Do not skip expanding account and period groups, as they are prerequisites for `map_lines`.
- Verify that `mapped_rows` is generated before publication to avoid candidate voids.
- If `dictionary_attached` is missing, `map_lines` will fail, requiring the dictionary to be loaded first.
- The `store_expanded` group is already available, but account and period expansions are required.