

# Skill: Data Processing Workflow for Worksheet Deliverables

**Application Procedure**  
1. **Inspect** the worksheet to identify available outputs, remaining work units, and required deliverables.  
2. **Sequence Operations** based on deliverable dependencies:  
   - For `store_expanded`: Apply `expand_store` directly (no prerequisites required).  
   - For `period_expanded`: Apply `expand_period` after verifying the period group is exposed.  
   - For `account_expanded`: Apply `expand_account` to unlock `source_rows`.  
   - For `mapped_rows`:  
     - Apply `index_accounts` (requires `dictionary_attached` and `source_rows`).  
     - Apply `map_lines` (requires `account_index` and `source_rows`).  
   - For `account_index`: Apply `index_accounts` after `expand_account` (produces `source_rows`).  
   - For `store_totals`: Apply `aggregate` after `map_lines` (requires `mapped_rows`).  
3. **Reuse existing outputs** (e.g., `dictionary_attached` from starting_stock).  
4. **Publish** when the deliverable is fully met (e.g., `mapped_rows`, `store_totals`, `account_expanded`).  

---

**Conditional Rules**  
- **Prerequisites** must be met before applying a tool:  
  - `expand_account` → `source_rows` (required for `map_lines`, `index_accounts`).  
  - `index_accounts` → `account_index` (required for `map_lines`).  
  - `map_lines` → `mapped_rows` (required for `aggregate`, `publish`).  
  - `expand_period` → period group must be exposed (untested: can it be applied after `expand_account`?).  
- **Avoid Redundant Steps**:  
  - Skip `expand_store`/`expand_period` if deliverable does not require them.  
  - Skip `load_dictionary` if `dictionary_attached` is already in starting_stock.  
- **Resource Constraints**:  
  - Apply tools in the order of least work unit cost (e.g., `inspect` and `publish` cost 0).  
  - Avoid applying tools with missing prerequisites (e.g., `expand_account` without `source_rows` voids the candidate).  

---

**Unresolved Cases**  
1. **Order Independence**:  
   - Can `expand_period` be applied before `expand_account` (untested)?  
   - Can `load_dictionary` be applied before `index_accounts` (e.g., if `account_index` is not required)?  

2. **Dependency Ambiguity**:  
   - Does `map_lines` require `account_index` or `source_rows` (both are prerequisites but untested)?  
   - Is `dictionary_attached` a prerequisite for `index_accounts` (e.g., in R12, failure occurred without it)?  

3. **Alternative Paths**:  
   - Could `aggregate` succeed without `mapped_rows` (e.g., if `store_totals` is a deliverable)?  
   - Could `expand_store` generate `source_rows` (untested, as R18 shows it does not).  

---

**Evidence-Ruled-Out Cases**  
- Applying `expand_store`/`expand_period` without their respective groups voids the candidate.  
- Reapplying `expand_*` tools after their output is already in starting_stock voids the candidate.  
- `load_dictionary` is unnecessary if `dictionary_attached` is already present.  
- `aggregate` is irrelevant for deliverables like `mapped_rows` (R10).  

---

**Example Workflow for `mapped_rows`**  
1. `inspect` → confirm `dictionary_attached` and `source_rows` (via `expand_account`).  
2. `index_accounts` → produce `account_index`.  
3. `map_lines` → produce `mapped_rows`.  
4. `publish` → end the order.  

**Note**: A single trajectory cannot confirm universal rules. This skill applies to cases where dependencies and deliverables align with the observed patterns.