# Generate Store Totals with Signed Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce signed store totals per period and reporting line while preserving year-end adjustment entries as separate records.

## Possible Strategies
1. Load account dictionary to enable mapping
2. Index accounts to create account_index
3. Map source rows to reporting lines
4. Aggregate mapped rows into store_totals
5. Publish final worksheet

## Retrieved Lessons
- **Load dictionary first**: `load_dictionary` must precede `index_accounts` to enable proper account mapping (from dependency-r10-r05)
- **Sequential processing**: Group expansions (store → period → account) must occur before mapping (from dependency-r10-r08)
- **Single aggregation**: Use `aggregate` directly on mapped_rows to produce store_totals (from dependency-r10-r07)
- **Preserve adjustments**: Avoid merging year-end adjustments by maintaining separate entries through proper grouping

## Execution Checklist
1. **Check dictionary status**: Use `inspect` to confirm `dictionary_attached` is available from starting stock
2. **Load dictionary**: Execute `load_dictionary` if missing (produces `dictionary_attached`)
3. **Verify account index**: Use `inspect` to confirm `account_index` is available from starting stock
4. **Build account index**: Execute `index_accounts` if missing (produces `account_index`)
5. **Confirm source rows**: Use `inspect` to verify `source_rows` is available from starting stock
6. **Map lines**: Execute `map_lines` on `source_rows` (produces `mapped_rows`)
7. **Aggregate totals**: Execute `aggregate` on `mapped_rows` (produces `store_totals`)
8. **Final verification**: Use `inspect` to confirm `store_totals` meets requirements
9. **Publish**: Execute `publish` when worksheet contains required signed totals

## Cautions
- Missing `dictionary_attached` or `account_index` will terminate the order
- Exceeding 4 work units will disable further processing
- Reusing completed operations (e.g., `expand_store`) will void the candidate
- Year-end adjustments must remain separate - improper aggregation will invalidate the deliverable

Current observations and environment feedback always override this skill.