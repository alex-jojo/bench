# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using worksheet expansions, indexing, and mapping tools to produce the required `mapped_rows` output.

## Possible Strategies
1. **Load the account dictionary** to establish account mappings.
2. **Expand the account group** to access account-specific data.
3. **Expand the store group** to ensure store-level context is available.
4. **Index accounts** to link source accounts to supplier records.
5. **Map lines** to assign reporting lines to original postings.
6. **Publish** the worksheet once `mapped_rows` is produced.

## Retrieved Lessons
- **dependency-r07-r05**: The sequence `index_accounts` + `expand_store` + `map_lines` is valid and sufficient for the task.
- **dependency-r07-r10**: `expand_account`, `index_accounts`, and `expand_store` must be applied in sequence before `map_lines`.
- **dependency-r07-r06**: `load_dictionary` is required before `index_accounts` to establish account mappings.
- **dependency-r07-r18**: `store_expanded` is a non-negotiable prerequisite for successful publication.

## Execution Checklist
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's account dictionary.
   - Ensures `account_index` can be built.
2. **Expand the account group** (`expand_account`) to open the account group.
   - Produces `account_expanded`, which is a prerequisite for `index_accounts`.
3. **Expand the store group** (`expand_store`) to open the store group.
   - Produces `store_expanded`, required for successful publication.
4. **Index accounts** (`index_accounts`) to link source accounts to supplier records.
   - Requires `dictionary_attached` and `account_expanded`.
5. **Map lines** (`map_lines`) to assign reporting lines to original postings.
   - Requires `account_index` and `source_rows` (available in starting stock).
6. **Publish** (`publish`) to submit the worksheet for delivery.
   - Confirmed when `mapped_rows` is produced and the worksheet meets the target.

## Cautions
- **Avoid reusing operations already applied**: Reapplying `expand_account`, `index_accounts`, or `map_lines` voids the candidate.
- **Ensure prerequisite outputs exist**: `dictionary_attached`, `account_expanded`, and `store_expanded` must be available before `index_accounts` and `map_lines`.
- **Check work units**: Each tool application consumes one work unit. Ensure sufficient resources (6 work units) for the sequence.
- **Publication dependency**: `store_expanded` is required for successful publication, even if other outputs are present.

Current observations and environment feedback always override this skill.