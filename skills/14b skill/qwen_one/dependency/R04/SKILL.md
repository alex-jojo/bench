

### Reusable Skill: Determine Required Output and Apply Dependent Operations

**Rule:**  
Identify the `required_output` from the work order and apply the minimal sequence of operations to generate it, respecting prerequisites and reusing existing outputs.  

**Applicability:**  
- **Store Expansion (`store_expanded`):** Use `expand_store` if not already in `starting_stock`.  
- **Account Expansion (`account_expanded`):** Use `expand_account` after ensuring `account_index` exists (via `index_accounts` if missing).  
- **Dictionary Attachment (`dictionary_attached`):** Use `load_dictionary` directly.  
- **Mapped Rows (`mapped_rows`):** Use `map_lines` after `load_dictionary` and `expand_period`.  
- **Store Totals (`store_totals`):** Use `aggregate` after `map_lines` and `load_dictionary`.  

**Unresolved Alternatives:**  
- For `account_expanded`, if `account_index` is missing, whether to generate it via `index_accounts` (as in R09) or proceed directly (if `account_index` is in `starting_stock`).  
- For `source_rows`, whether `expand_period` or `expand_store` is required (R08 vs. R14).  

**Counterexamples:**  
- **Failed Trajectory R11:** Attempted `expand_account` without `account_index` (prerequisite missing).  
- **Failed Trajectory R18:** Published before `period_expanded` was completed, leading to rejection.  

**Action Plan:**  
1. **Inspect** available outputs to identify missing prerequisites.  
2. Apply operations in the order of dependencies (e.g., `load_dictionary` → `expand_period` → `map_lines` → `aggregate`).  
3. **Publish** only when the `required_output` is present and all dependencies are satisfied.  

**Citations:**  
- Success: R01 (store_expanded), R05 (mapped_rows), R07 (store_totals).  
- Failures: R11 (missing account_index), R18 (incomplete period_expanded).