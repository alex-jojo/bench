# Ledger Close: Store-Period Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial worksheet processing to generate store-level totals by period, ensuring alignment with reporting lines and deliverable criteria.

## Possible Strategies
1. **Expand Groups**: Apply `expand_period` and `expand_store` to materialize grouping keys for period and store.
2. **Prepare Data**: Use `load_dictionary` to attach the account dictionary, then `index_accounts` to build the batch index.
3. **Map Lines**: Apply `map_lines` to assign reporting lines after account expansion.
4. **Aggregate**: Use `aggregate` to produce `store_totals` for publication.
5. **Publish**: Submit the worksheet once all required outputs are present.

## Retrieved Lessons
- **Group Expansion Sequence**: Follow `expand_period` → `expand_store` to generate `period_expanded` and `store_expanded` (dependency-r02-r01, dependency-r02-r10).
- **Reporting Line Mapping**: Use `load_dictionary` → `index_accounts` → `map_lines` to generate `mapped_rows` (dependency-r02-r06).
- **Period-Based Grouping**: Ensure `aggregate` is applied after mapping to produce `store_totals` (dependency-r02-r07).

## Execution Checklist
- [ ] Expand period group using `expand_period` to generate `period_expanded`.
- [ ] Expand store group using `expand_store` to generate `store_expanded`.
- [ ] Load account dictionary using `load_dictionary` to attach `dictionary_attached`.
- [ ] Index accounts using `index_accounts` to generate `account_index`.
- [ ] Expand account group using `expand_account` to generate `account_expanded`.
- [ ] Map lines using `map_lines` to generate `mapped_rows`.
- [ ] Aggregate data using `aggregate` to produce `store_totals`.
- [ ] Publish the worksheet using `publish` once `store_totals` is available.

## Cautions
- **No Repeats**: Avoid reapplying expansions (e.g., `expand_period` or `expand_store`) if already performed, as it voids the candidate.
- **Prerequisite Checks**: Ensure `dictionary_attached`, `account_index`, and `account_expanded` are available before `map_lines`.
- **Work Units**: Monitor remaining work units to avoid exceeding limits during multi-step operations.
- **Environment Feedback**: Prioritize steps based on real-time observations (e.g., if `store_expanded` is already present, skip `expand_store`).

Current observations and environment feedback always override this skill.