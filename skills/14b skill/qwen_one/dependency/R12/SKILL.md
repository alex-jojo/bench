

### Reusable Skill: Determine Required Output and Apply Dependent Expansions

**Rule:**  
For each work order, identify the `required_output` and apply the minimal sequence of operations to generate it, respecting dependencies and starting_stock.  

**Applicability:**  
- **Account Expansion (`account_expanded`):**  
  - Apply `expand_account` if not already in `starting_stock`.  
  - Publish once `account_expanded` is available.  

- **Store Expansion (`store_expanded`):**  
  - Apply `expand_account` (if missing), then `expand_store`.  
  - Publish once `store_expanded` is available.  

- **Period Expansion (`period_expanded`):**  
  - Apply `expand_account`, `expand_store`, then `expand_period`.  
  - Publish once `period_expanded` is available.  

- **Dictionary Attachment (`dictionary_attached`):**  
  - Apply `load_dictionary` (if missing).  
  - Publish once `dictionary_attached` is available.  

- **Reporting Lines (`mapped_rows`):**  
  - Ensure `dictionary_attached` (via `load_dictionary`), `expand_period`, and `map_lines`.  
  - Publish once `mapped_rows` is available.  

- **Store Totals (`store_totals`):**  
  - Ensure `dictionary_attached`, `map_lines`, and `aggregate`.  
  - Publish once `store_totals` is available.  

**Unresolved Cases:**  
- Some trajectories (e.g., R05, R06) required `index_accounts` or `account_index` for `mapped_rows`, but this was already in `starting_stock`.  
- `load_dictionary` and `index_accounts` may be prerequisites for `mapped_rows` or `store_totals` depending on context.  

**Counterexamples:**  
- **R11, R12, R13, R14, R15, R16, R17, R18, R19, R20:**  
  Failed due to missing prerequisites (e.g., applying `expand_store` without `account_expanded` or `load_dictionary` before `map_lines`).  

**Action Plan:**  
1. Use `inspect` to verify `starting_stock` and available outputs.  
2. Apply expansions (`expand_account`, `expand_store`, `expand_period`) in order up to the required output.  
3. Use `load_dictionary` or `index_accounts` if needed for downstream steps.  
4. Finalize with `map_lines` or `aggregate` as required.  
5. Publish only when the `required_output` is confirmed.  

**Note:** Always check `starting_stock` to avoid redundant steps. If the required output is already present, skip processing and publish directly.