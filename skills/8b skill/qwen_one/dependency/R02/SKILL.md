

### Reusable Skill: **Materialize Group Keys and Index for Reporting**

**Supported Rules:**
1. **Expand Groups in Order**: Expand `period` first, followed by `store`, then `account` (if required). This ensures dependencies are met for subsequent operations (e.g., `map_lines` requires `account_expanded` and `period_expanded`).
2. **Load Dictionary if Missing**: Use `load_dictionary` if the starting stock does not already include `dictionary_attached`. This is critical for `index_accounts` and `map_lines`.
3. **Index Accounts Before Mapping**: Use `index_accounts` to link source accounts to supplier keys, which is a prerequisite for `map_lines` to assign reporting lines.
4. **Aggregate Totals if Required**: Use `aggregate` to produce `store_totals` after mapping lines, ensuring totals are grouped by period, store, and reporting line.
5. **Publish Only When Ready**: Publish after all required outputs (e.g., `period_expanded`, `store_expanded`, `mapped_rows`, or `store_totals`) are available and validated.

**Applicability:**
- **Target Outputs**: 
  - `period_expanded`, `store_expanded`, `account_expanded`, `account_index`, `mapped_rows`, or `store_totals`.
- **Starting Stock**: 
  - Must include `base_worksheet`. `dictionary_attached` is optional but required for `index_accounts` and `map_lines`.

**Unresolved Cases:**
- **Optional Steps**: 
  - If the target does not require aggregation (e.g., `period_expanded`), skip `aggregate`. 
  - If `dictionary_attached` is already present, skip `load_dictionary`.
- **Order Flexibility**: 
  - If the target requires only `store_expanded`, skip `account_expanded` and `index_accounts`. 
  - If `mapped_rows` is the target, skip `aggregate` and `store_totals`.

**Examples from Trajectories:**
- **R01 (period_expanded)**: Expand `period` directly, skip others.  
- **R03 (account_expanded)**: Expand `period` → `store` → `account`.  
- **R07 (store_totals)**: Expand `period` → `store` → `account` → `map_lines` → `aggregate`.  
- **R04 (account_index)**: Load `dictionary` → `index_accounts` → publish.  

**Counterexamples:**
- **R11 (store_expanded)**: Failed due to invalid `expand_store` call after candidate was voided.  
- **R12 (account_index)**: Failed because `index_accounts` was called without required `account_expanded`.  

This skill balances efficiency (minimal calls) with correctness, adapting to varying targets while avoiding irreversible failures.