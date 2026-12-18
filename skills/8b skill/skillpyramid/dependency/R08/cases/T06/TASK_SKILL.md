# Generate Store Totals for Reporting Deliverables

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals (`store_totals`) by expanding the store group, loading the account dictionary, mapping lines to reporting structure, and aggregating results for delivery.

## Possible Strategies
1. Expand the store group to unlock `store_expanded` (required for aggregation).
2. Load the account dictionary (`dictionary_attached`) to enable line mapping.
3. Index accounts (`account_index`) to link source accounts to supplier keys.
4. Map lines (`mapped_rows`) using expanded store and attached dictionary.
5. Aggregate mapped rows into `store_totals` grouped by period, store, and reporting line.
6. Publish `store_totals` once all prerequisites are satisfied.

## Retrieved Lessons
- **Expand store group**: Use `expand_store` to materialize `store_expanded` (missing in starting stock).  
- **Load dictionary**: Attach the account dictionary via `load_dictionary` to enable mapping.  
- **Index accounts**: Use `index_accounts` to create `account_index` for linking source accounts to keys.  
- **Map lines**: Apply `map_lines` with `account_index` and `dictionary_attached` to produce `mapped_rows`.  
- **Aggregate totals**: Use `aggregate` to generate `store_totals` with period/store/reporting line grouping.  

## Execution Checklist
1. **Check prerequisites**:  
   - Confirm `period_expanded` (from starting stock) and `base_worksheet` (source_rows) are available.  
   - Ensure no prior expansions of `store` group (supplier or order).  

2. **Expand store group**:  
   - Action: `expand_store` → Produces `store_expanded`.  
   - Verify `store_expanded` appears in `available_outputs`.  

3. **Load account dictionary**:  
   - Action: `load_dictionary` → Produces `dictionary_attached`.  
   - Verify `dictionary_attached` is available.  

4. **Index accounts**:  
   - Action: `index_accounts` → Produces `account_index`.  
   - Verify `account_index` is available.  

5. **Map lines to reporting structure**:  
   - Action: `map_lines` → Produces `mapped_rows`.  
   - Verify `mapped_rows` is available in `available_outputs`.  

6. **Aggregate totals**:  
   - Action: `aggregate` → Produces `store_totals`.  
   - Verify `store_totals` is available and matches grouping keys (period, store, reporting line).  

7. **Publish deliverable**:  
   - Action: `publish` → Submit `store_totals` as final output.  
   - Confirm `store_totals` is unvoided and meets delivery requirements.  

## Cautions
- **Single-use operations**: Reapplying `expand_store` or `load_dictionary` voids the candidate.  
- **Prerequisites**: Ensure `store_expanded`, `dictionary_attached`, and `account_index` are available before mapping.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  
- **No redundant steps**: Skip period expansion (already in starting stock).  

Current observations and environment feedback always override this skill.