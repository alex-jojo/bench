

# Comprehensive Skill: Work Order Processing with Conditional Dependencies  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to verify `available_outputs`, `starting_stock`, and remaining work units.  
2. **Determine Deliverable**: Identify the required output (e.g., `period_expanded`, `store_totals`, `mapped_rows`).  
3. **Execute Prerequisite Steps**:  
   - If `dictionary_attached` is missing, call `load_dictionary`.  
   - For `account_expanded`/`store_expanded`/`period_expanded`, expand the corresponding group.  
   - For `account_index`, ensure `dictionary_attached` is present before calling `index_accounts`.  
   - For `mapped_rows`, confirm `account_index` and `store_expanded` are available before `map_lines`.  
   - For `store_totals`, ensure `mapped_rows` is available before `aggregate`.  
4. **Publish**: Once the deliverable is met, call `publish`.  

---

## Conditional Rules  
### **1. Direct Expansion for Simple Outputs**  
- **If** required output is `period_expanded` **and** `base_worksheet` is available:  
  - Call `expand_period` → `publish`.  
  - **Exception**: If `period_expanded` is already in `starting_stock`, skip expansion.  

- **If** required output is `account_expanded` **and** `base_worksheet` and `dictionary_attached` are present:  
  - Call `expand_account` → `publish`.  
  - **Exception**: If `account_expanded` is already in `starting_stock`, skip expansion.  

- **If** required output is `store_expanded` **and** `base_worksheet` is available:  
  - Call `expand_period` → `expand_account` → `expand_store` → `publish`.  
  - **Exception**: If `store_expanded` is already in `starting_stock`, skip expansion.  

### **2. Mapping and Indexing Dependencies**  
- **If** required output is `mapped_rows`:  
  - Ensure `dictionary_attached` is present (via `load_dictionary` if missing).  
  - Expand `period`, `account`, and `store` groups to unlock `source_rows`.  
  - Call `index_accounts` → `map_lines` → `publish`.  
  - **Exception**: If `source_rows` or `account_index` are already available, skip redundant steps.  

- **If** required output is `store_totals`:  
  - Ensure `mapped_rows` is available via `map_lines` (see above).  
  - Call `aggregate` → `publish`.  
  - **Exception**: If `store_totals` is already in `starting_stock`, skip aggregation.  

### **3. Critical Prerequisites**  
- **If** `map_lines` is called:  
  - **Must** have `account_index` and `source_rows` available.  
  - **Failure**: Voided candidate (e.g., trajectory R15).  

- **If** `index_accounts` is called:  
  - **Must** have `dictionary_attached` available.  
  - **Failure**: Voided candidate (e.g., trajectory R12).  

- **If** `expand_store` is called:  
  - **Must** have `account_expanded` and `period_expanded` available.  
  - **Failure**: Voided candidate (e.g., trajectory R13).  

### **4. Redundancy and Overwriting**  
- **If** `dictionary_attached` is already in `starting_stock`:  
  - Calling `load_dictionary` voids the candidate (e.g., trajectory R14).  
- **If** `expand_period`/`expand_account`/`expand_store` is already performed:  
  - Reapplying them voids the candidate.  

---

## Unresolved Cases  
1. **Conflicting Sequences**:  
   - **Case**: If `store_expanded` is required but `period_expanded` is missing, does `expand_store` still work?  
   - **Status**: Uncertain (trajectory R13 rules out `expand_store` without `account_expanded`, but not `period_expanded`).  

2. **Optional Dependencies**:  
   - **Case**: Is `period_expanded` required for `store_expanded`?  
   - **Status**: Uncertain (trajectory R13 rules out `expand_store` without `account_expanded`, but not `period_expanded`).  

3. **Redundant Steps**:  
   - **Case**: Can `expand_account` be skipped if `account_index` is already available?  
   - **Status**: Uncertain (trajectory R11 shows `expand_account` fails without `source_rows`, but not `account_index`).  

4. **Aggregation vs. Mapping**:  
   - **Case**: Is `aggregate` required for `store_totals` if `mapped_rows` is already present?  
   - **Status**: Uncertain (trajectory R17 shows `aggregate` fails without `mapped_rows`, but not if `store_totals` is already present).  

5. **Tool Reuse**:  
   - **Case**: Can `expand_period`/`expand_account` be reused after being performed by the supplier?  
   - **Status**: Uncertain (tool descriptions state processing is single-use; trajectory R18 confirms this).  

---

## Notes  
- **Generalization**: Rules are context-specific to the observed instance. For example, `expand_period` alone may not suffice for `store_expanded` in other cases.  
- **Failure Handling**: Failed submissions only invalidate the current path for the observed case.  
- **Optimization**: Prioritize minimal steps (e.g., `expand_period` directly for `period_expanded`) to reduce call count.  

This skill synthesizes all dependencies, prerequisites, and exceptions from the sources, ensuring executable guidance while acknowledging unresolved ambiguities.