# Generate Store Totals from Period Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period, store, and reporting line by leveraging existing period expansion and required indexing operations.

## Possible Strategies
1. Verify period_expanded availability from starting_stock
2. Load account dictionary (load_dictionary) to attach dictionary_attached
3. Index accounts (index_accounts) to create account_index
4. Expand store group (expand_store) to produce store_expanded
5. Map reporting lines (map_lines) using account_index to generate mapped_rows
6. Aggregate (aggregate) to compute store_totals by period, store, and line

## Retrieved Lessons
- Use load_dictionary and index_accounts for foundational setup (dependency-r02-r07)
- Follow period → store → account expansion sequence (sequential-account-expansion)
- Ensure dictionary_attached and account_index before expanding groups (dependency-r02-r08)

## Execution Checklist
1. **Verify period_expanded**: Confirm period_expanded is in available_outputs (from starting_stock)
2. **Load Dictionary**: Execute `load_dictionary` to produce dictionary_attached
3. **Index Accounts**: Execute `index_accounts` to produce account_index
4. **Expand Store**: Execute `expand_store` to produce store_expanded
5. **Map Lines**: Execute `map_lines` using account_index to produce mapped_rows
6. **Aggregate Totals**: Execute `aggregate` to produce store_totals
7. **Publish**: Execute `publish` when store_totals is confirmed in available_outputs

## Cautions
- Requires period_expanded to be already available in starting_stock
- Must complete dictionary loading and account indexing before expansion
- Resource limits (6 work units) may require optimizing step order
- Fails if any prerequisite output (dictionary_attached, account_index) is missing
- Ensure no redundant operations after publication