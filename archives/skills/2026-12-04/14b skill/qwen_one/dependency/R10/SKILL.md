

### Reusable Skill for Ledger Work Orders

#### **Rule Summary**
1. **Identify Required Output**: Determine the target output (e.g., `store_expanded`, `account_index`, `mapped_rows`, `store_totals`) from the work order.
2. **Check Prerequisites**: Ensure required prerequisites (e.g., `dictionary_attached` for `index_accounts`, `account_index` for `map_lines`) are present in `starting_stock` or generated via prior steps.
3. **Execute Minimal Steps**:
   - For **`store_expanded`**, **`period_expanded`**, or **`account_expanded`**: Use the corresponding `expand_*` tool if the output is missing.
   - For **`account_index`**: Use `index_accounts` after confirming `dictionary_attached` is available (via `load_dictionary` if needed).
   - For **`mapped_rows`**: Use `map_lines` after `account_index` and any required expansions (`expand_account`, `expand_period`, `expand_store`).
   - For **`store_totals`**: Use `aggregate` after `mapped_rows` is generated.
4. **Publish Immediately**: Submit the worksheet once the required output is achieved, avoiding redundant steps.

#### **Applicability**
- **Success Cases**: Trajectories like R01–R10 succeeded by directly expanding the required group (e.g., `expand_store` for `store_expanded`) or completing dependent steps (e.g., R05: `index_accounts` → `expand_account` → `map_lines`).
- **Failure Cases**: Trajectories R11–R20 failed due to missing prerequisites (e.g., R11 attempted `expand_period` without `dictionary_attached`) or incorrect ordering (e.g., R17 used `aggregate` before `map_lines`).

#### **Unresolved Alternatives**
- **Ambiguous Dependencies**: When multiple paths could generate the required output (e.g., `store_expanded` might require `expand_store` or `aggregate` if derived from `mapped_rows`).
- **Starting Stock Variability**: If `dictionary_attached` is missing, `load_dictionary` must be called, but this is not always explicitly required in the tool list (see R04 vs. R12).

#### **Example Application**
- **Target**: `mapped_rows`  
  **Steps**:  
  1. Confirm `dictionary_attached` is present (via `load_dictionary` if missing).  
  2. Run `index_accounts` to generate `account_index`.  
  3. Expand `account`, `period`, and `store` as needed.  
  4. Use `map_lines` to produce `mapped_rows`.  
  5. Publish.  

- **Target**: `store_totals`  
  **Steps**:  
  1. Ensure `mapped_rows` is available (via `map_lines` if missing).  
  2. Use `aggregate` to generate `store_totals`.  
  3. Publish.  

This skill prioritizes minimal calls by reusing existing outputs and avoiding redundant expansions.