# Store Close Aggregation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Worksheet aggregation pipeline to produce store_totals matching the target signature for all required periods/stores

## Possible Strategies
Sequence account indexing, store expansion, line mapping, and aggregation to produce signed totals while respecting single-use processing constraints

## Retrieved Lessons
- **dependency-r07-r07** confirms the necessity of index_accounts → map_lines → aggregate → publish workflow pattern
- **dependency-r07-r10** establishes that account/store expansion must precede mapping operations
- **dependency-r07-r05** demonstrates resource-aware sequencing of expansion and mapping operations

## Execution Checklist
1. Verify period_expanded is present (already in starting_stock)
2. Check for account_expanded: if missing, use `expand_account` to unlock account group
3. Check for store_expanded: if missing, use `expand_store` to unlock source_rows
4. Ensure account_index exists: if missing, use `index_accounts` to create batch linkage
5. Confirm source_rows availability (required for map_lines)
6. Execute `map_lines` to assign reporting lines to postings
7. Run `aggregate` with grouping keys (period, store, reporting line) to produce store_totals
8. Validate store_totals matches target signature
9. Use `publish` to submit worksheet when deliverable is complete

## Cautions
- Avoid re-expanding already processed groups (wastes work units)
- Monitor work_units to prevent premature exhaustion (only 6 available)
- Ensure all mapping prerequisites (source_rows, account_index) are available
- Verify output freshness before aggregation (some operations may require re-expansion)
- Do not skip `index_accounts` even if dictionary_attached exists (may still be required for batch linkage)

Current observations and environment feedback always override this skill.