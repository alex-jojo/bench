---
name: dependency-r07-r07
description: |
  Provisional Skill: Store Close Schedule Processing
---

### Provisional Skill: Store Close Schedule Processing

**Supported Rule**:  
When the target is to deliver one signed total per period, store, and reporting line (i.e., `store_totals`), the required processing sequence is:  
1. **Index accounts** (`index_accounts`) to link source accounts to supplier records.  
2. **Map lines** (`map_lines`) to assign reporting lines to postings.  
3. **Aggregate** (`aggregate`) to produce grouped totals.  
4. **Publish** (`publish`) once `store_totals` is available.  

**Applicability**:  
This sequence is valid when:  
- The starting_stock includes `source_rows`, expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), and the dictionary is attached (`dictionary_attached`).  
- No prior processing steps (e.g., `index_accounts`, `map_lines`) have been applied, as these are single-use operations.  

**Observations from R07**:  
- Initial missing outputs: `account_index`, `mapped_rows`, `store_totals`.  
- After `index_accounts`, `map_lines`, and `aggregate`, all required outputs were fulfilled.  
- Publication succeeded with 4 calls (optimal for this case).  

**Unresolved Cases**:  
- **Untested possibilities**: Could `expand_account`/`expand_period`/`expand_store` be required if starting_stock lacked expanded groups? (Not tested here, as they were already present.)  
- **Evidence rules out**: No need to call `load_dictionary` or `inspect` in this scenario, as the dictionary was already attached, and processing steps were deterministic.  

**Alternative Explanations**:  
- If `source_rows` were missing, `map_lines` might fail.  
- If `account_index` were incomplete, `aggregate` might produce invalid totals.  

**Caveat**: A single trajectory cannot confirm this as an *always* rule. Other configurations (e.g., missing expanded groups, unattached dictionaries) may require different steps.
