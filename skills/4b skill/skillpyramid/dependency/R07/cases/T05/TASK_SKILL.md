# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each original posting by processing the worksheet with the necessary tools, ensuring the final output `mapped_rows` is produced and published.

## Possible Strategies
1. **Load the account dictionary** to establish the mapping between accounts and supplier records.
2. **Expand the account group** to generate `account_expanded`, which is required for indexing.
3. **Index the accounts** to create `account_index`, linking source accounts to supplier records.
4. **Expand the store group** to generate `store_expanded`, a prerequisite for mapping lines.
5. **Map the lines** to assign reporting lines to original postings, producing `mapped_rows`.
6. **Publish** the worksheet once `mapped_rows` is confirmed as the deliverable.

## Retrieved Lessons
- **`load_dictionary`** must be applied first to provide the account mapping required for `index_accounts`.
- **`expand_account`** is necessary to generate `account_expanded`, which is a prerequisite for `index_accounts`.
- **`expand_store`** is required to produce `store_expanded`, which is needed for `map_lines`.
- **`map_lines`** depends on both `account_index` and `store_expanded` to generate `mapped_rows`.
- **`publish`** is only valid once `mapped_rows` is present and the worksheet meets the target deliverable.

## Execution Checklist
1. **Check** that `dictionary_attached` is available (if not, apply `load_dictionary`).
2. **Apply** `expand_account` to generate `account_expanded` if missing.
3. **Apply** `index_accounts` to create `account_index` using the dictionary.
4. **Apply** `expand_store` to generate `store_expanded`.
5. **Apply** `map_lines` to assign reporting lines, producing `mapped_rows`.
6. **Verify** that `mapped_rows` is present and the worksheet meets the target deliverable.
7. **Publish** the worksheet once the deliverable is confirmed.

## Cautions
- **Ensure** all prerequisites (e.g., `dictionary_attached`, `account_expanded`, `store_expanded`) are met before applying `map_lines`.
- **Monitor** work units and release candidates to avoid exceeding limits.
- **Avoid** reapplying tools that have already been used, as this voids the candidate and ends the order.
- **Check** the current worksheet state via `inspect` to confirm outputs and resource availability before proceeding.
- **Do not** skip `expand_store` or `index_accounts`, as they are critical for generating `mapped_rows`.

Current observations and environment feedback always override this skill.