

### Reusable Skill for Ledger Work Orders

**Rule:**
- **Target Output Mapping:**  
  Use the required output to determine the sequence of operations:  
  - `store_expanded`: `expand_store` → `publish`  
  - `account_expanded`: `expand_account` → `publish`  
  - `period_expanded`: `expand_store` → `expand_account` → `expand_period` → `publish`  
  - `account_index`: Check if `dictionary_attached` is in `starting_stock`. If not, `load_dictionary` → `index_accounts` → `publish`  
  - `mapped_rows`: Ensure `account_index` exists (via `index_accounts` if needed) → `expand_period` → `map_lines` → `publish`  
  - `store_totals`: Ensure `mapped_rows` exists (via `map_lines` if needed) → `aggregate` → `publish`  
  - `source_rows`: `expand_store` → `expand_account` → `expand_period` → `publish`  
  - `dictionary_attached`: `load_dictionary` → `publish`  

**Applicability:**  
- This rule applies to all work orders where the required output is one of the listed targets.  
- Prerequisites (e.g., `dictionary_attached` for `index_accounts`) are enforced to avoid voiding operations.  

**Unresolved Cases:**  
- **Order of expansions (`expand_store`, `expand_account`, `expand_period`):** While successful trajectories often expand `store` first, some cases (e.g., `source_rows`) may require all three expansions. No evidence of failure from reordering expansions suggests flexibility, but `expand_store` is prioritized in most cases.  
- **Redundant operations:** If `starting_stock` already contains required outputs (e.g., `dictionary_attached`), the skill skips redundant steps (e.g., `load_dictionary`).  

**Examples from Trajectories:**  
- **R01 (store_expanded):** `expand_store` → `publish` ✅  
- **R02 (account_expanded):** `expand_store` (irrelevant) → `expand_account` → `publish` ✅  
- **R04 (account_index):** `load_dictionary` (since `dictionary_attached` not in `starting_stock`) → `index_accounts` → `publish` ✅  
- **R05 (mapped_rows):** `index_accounts` → `expand_period` → `map_lines` → `publish` ✅  
- **R11 (account_expanded):** Failed due to missing `dictionary_attached` before `expand_account` ❌  

**Counterexample Check:**  
- **R12 (account_index):** Attempted `expand_account` before `load_dictionary` → voided ❌ (validated the need to load the dictionary first).  
- **R18 (period_expanded):** Published without `source_rows` → rejected ❌ (validated that `source_rows` is a prerequisite for `period_expanded`).  

**Conclusion:**  
This skill ensures minimal calls by reusing existing outputs and ordering operations to meet prerequisites. Flexibility exists in expansion order unless explicitly required by the target output.