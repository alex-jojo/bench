

### Reusable Skill for Ledger Work Orders

**Rule:**  
To complete a work order, identify the required output (e.g., `account_expanded`, `mapped_rows`, `store_totals`) and apply the corresponding tool in the correct sequence, ensuring prerequisites are met. Publish once the required output is available.

---

**Applicability:**  
- **Required Output Mapping:**  
  - `account_expanded` → Use `expand_account`  
  - `period_expanded` → Use `expand_period`  
  - `store_expanded` → Use `expand_store`  
  - `dictionary_attached` → Use `load_dictionary`  
  - `mapped_rows` → Use `map_lines` (requires `dictionary_attached` and `source_rows`)  
  - `store_totals` → Use `aggregate` (requires `mapped_rows` and `period_expanded`)  

- **Prerequisite Checks:**  
  Use `inspect` to verify available outputs before applying tools. For example:  
  - `map_lines` requires `dictionary_attached` and `source_rows` (often generated via `expand_store`).  
  - `aggregate` requires `mapped_rows` and `period_expanded`.  

- **Order of Operations:**  
  Follow dependencies:  
  `base_worksheet` → `expand_account`/`expand_period`/`expand_store` → `load_dictionary` → `map_lines` → `aggregate` → `publish`.

---

**Unresolved Cases:**  
- **Ambiguous Dependencies:**  
  - If `source_rows` is missing, `expand_store` may be required (e.g., R03, R08).  
  - If `account_index` is needed but missing, `index_accounts` may be required (e.g., R09).  

- **Multiple Valid Paths:**  
  - For `mapped_rows`, both `load_dictionary` + `expand_store` (R05) and `load_dictionary` + `expand_period` + `expand_store` (R10) work.  
  - For `store_totals`, `aggregate` can be applied after `map_lines` (R07) or after `expand_store` + `map_lines` (R20, which failed due to incorrect final step).  

---

**Counterexamples:**  
- **Failure due to missing prerequisites:**  
  - R11: `expand_period` applied before `account_index` or `dictionary_attached` (caused void).  
  - R13: `expand_store` applied without `dictionary_attached` (caused void).  

- **Failure due to incorrect final step:**  
  - R18: Published without `source_rows` (rejected).  
  - R20: Applied `aggregate` instead of publishing after `source_rows` (rejected).  

---

**Action Plan:**  
1. Use `inspect` to identify missing outputs and available tools.  
2. Apply tools in dependency order (e.g., expand → load → map → aggregate).  
3. Publish only when the required output is present and no further steps are needed.  

**Note:** If multiple paths exist, prioritize steps that align with the work order’s target (e.g., `source_rows` for "posting register" tasks).