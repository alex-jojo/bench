

### Reusable Skill for Work Order Processing

#### **Supported Rules**
1. **Required Output Mapping**  
   - **`account_expanded`**: Apply `expand_account` directly.  
   - **`store_expanded`**: Apply `expand_store` directly.  
   - **`period_expanded`**: Apply `expand_period` directly.  
   - **`account_index`**: Apply `index_accounts` (requires `dictionary_attached` in starting_stock).  
   - **`mapped_rows`**: Apply `index_accounts` → `expand_period` → `map_lines`.  
   - **`store_totals`**: Apply `index_accounts` → `map_lines` → `aggregate`.  
   - **`source_rows`**: Apply `expand_account` → `expand_store` → `expand_period`.  

2. **Prerequisite Checks**  
   - Ensure `dictionary_attached` is present before using `index_accounts`.  
   - Avoid applying tools with missing prerequisites (e.g., `expand_store` without `dictionary_attached` or `account_expanded`).  

3. **Efficient Publication**  
   - Publish immediately after the required output is generated (e.g., `account_expanded` in R01, `mapped_rows` in R05).  
   - Inspect only if needed to confirm prerequisites or available outputs.  

#### **Unresolved Alternatives**  
- **`dictionary_attached`**: If missing, `load_dictionary` must be applied first (e.g., R06, R10).  
- **`source_rows`**: May require `expand_account`, `expand_store`, and `expand_period` in sequence (R08).  

#### **Counterexample Analysis**  
- **Failed Trajectories (e.g., R11, R12)**:  
  - Attempted `expand_store` or `index_accounts` without `dictionary_attached` or `account_expanded`, causing irreversible failure.  
  - **Rule**: Always verify prerequisites (e.g., `dictionary_attached` for `index_accounts`) before applying dependent tools.  

#### **Key Observations**  
- **Success Factors**:  
  - Directly targeting the required output with minimal steps (e.g., R03 used 3 expansions for `period_expanded`).  
  - Correct tool ordering (e.g., `index_accounts` → `map_lines` → `aggregate` for `store_totals` in R07).  
- **Failure Factors**:  
  - Premature tool application (e.g., R11’s `expand_store` without `dictionary_attached`).  
  - Missing intermediate steps (e.g., R19’s failed publication due to incomplete `source_rows`).  

#### **Applicability**  
This skill applies to work orders requiring **materialization of keys** (e.g., `account_expanded`, `store_expanded`) or **derived outputs** (e.g., `mapped_rows`, `store_totals`). Adjust tool sequences based on starting_stock and required_output.