

### Reusable Skill: Determine Required Output and Apply Corresponding Expansions/Processing

**Rule:**  
Identify the `required_output` from the work order. Perform the minimal sequence of expansions and processing steps necessary to generate that output, ensuring prerequisites are met. Publish once the required output is available.

**Applicability:**  
- **Period Expansion (`period_expanded`):** Use `expand_period` only.  
- **Store Expansion (`store_expanded`):** Use `expand_period` + `expand_store`.  
- **Account Expansion (`account_expanded`):** Use `expand_period` + `expand_store` + `expand_account`.  
- **Account Index (`account_index`):** Use `load_dictionary` (if missing) + `index_accounts`.  
- **Mapped Rows (`mapped_rows`):** Use `load_dictionary` (if missing) + `index_accounts` + `expand_account` + `map_lines`.  
- **Store Totals (`store_totals`):** Use `load_dictionary` (if missing) + `index_accounts` + `map_lines` + `aggregate`.  
- **Source Rows (`source_rows`):** Use `expand_period` + `expand_store` + `expand_account`.  

**Unresolved Alternatives:**  
- If `dictionary_attached` is missing but not required for the output, skip `load_dictionary`.  
- If `required_output` is already present in `starting_stock`, skip redundant steps.  

**Examples:**  
- **R01 (period_expanded):** `expand_period` → `publish`.  
- **R05 (mapped_rows):** `index_accounts` → `expand_account` → `map_lines` → `publish`.  
- **R07 (store_totals):** `index_accounts` → `map_lines` → `aggregate` → `publish`.  

**Counterexamples:**  
- **R11 (store_expanded):** Failed due to incorrect order (no `load_dictionary` needed, but `expand_store` was applied without prerequisites).  
- **R18 (account_expanded):** Published prematurely without verifying `source_rows` availability.  

**Key Constraints:**  
- Avoid applying tools with missing prerequisites (e.g., `map_lines` requires `account_index`).  
- Publish only when the `required_output` is explicitly present in `available_outputs`.  
- Use `inspect` to confirm prerequisites before proceeding.  

This skill prioritizes minimal steps and correct sequencing to meet the deliverable while avoiding voids or rejections.