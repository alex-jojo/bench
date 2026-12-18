

# Unified Skill: Task Execution for Financial Worksheet Processing

## Application Procedure
1. **Initial Inspection**: Use `inspect` to confirm available outputs, required deliverable, and resource limits.  
2. **Prerequisite Validation**:  
   - If `dictionary_attached` is missing, execute `load_dictionary` first.  
   - If `source_rows` is required, ensure `expand_store`, `expand_account`, and `expand_period` are completed.  
3. **Tool Selection Based on Deliverable**:  
   - **`store_expanded`**: Directly apply `expand_store`.  
   - **`period_expanded`**: Directly apply `expand_period`.  
   - **`account_expanded`**: Expand `store` first, then `account`.  
   - **`mapped_rows`**: Execute `index_accounts` → `expand_period` → `map_lines`.  
   - **`store_totals`**: Execute `index_accounts` → `map_lines` → `aggregate`.  
4. **Publication**: Once the required output is in `available_outputs`, use `publish` to submit.  

---

## Conditional Rules
- **Direct Expansion**:  
  - If the deliverable is `store_expanded`, `period_expanded`, or `account_expanded`, expand the corresponding group directly.  
  - **Exception**: For `account_expanded`, expand `store` first (unless `store_expanded` is already present).  
- **Mapping Dependency**:  
  - `map_lines` requires `account_index` and `period_expanded` (or `store_expanded` if required).  
  - If `source_rows` is available, `map_lines` can be skipped for `mapped_rows`.  
- **Aggregation**:  
  - `aggregate` requires `mapped_rows` and grouping keys (e.g., `store_expanded`).  
  - Avoid `aggregate` if the deliverable is `source_rows`.  
- **Dictionary Attachment**:  
  - `load_dictionary` must precede `index_accounts` or `map_lines`.  
  - If `dictionary_attached` is already in `starting_stock`, skip `load_dictionary`.  
- **Publication Validity**:  
  - Only publish if the required output is explicitly in `available_outputs`.  
  - Failing to meet prerequisites (e.g., missing `source_rows`) voids the candidate.  

---

## Unresolved Cases
- **Tool Order Ambiguity**:  
  - The sequence of `expand_account` and `expand_period` may vary without affecting outcomes.  
  - `expand_store` might be required in some cases if `store_expanded` is not preloaded.  
- **Prerequisite Conflicts**:  
  - If `source_rows` is missing, `map_lines` or `aggregate` will fail, but this does not confirm a universal "always" rule.  
  - `expand_period` may fail if unexpanded groups (e.g., `store_expanded`) are missing, but this is context-specific.  
- **Generalization Limitations**:  
  - Rules for `store_expanded` or `period_expanded` do not apply to other outputs like `mapped_rows` or `store_totals`.  
  - A single success or failure does not validate or invalidate a rule for all work orders.  

---

## Key Constraints
- **Single-Use Tools**: Applying an operation already performed by the supplier or during this order permanently voids the candidate.  
- **Resource Efficiency**: Minimize calls by reusing existing outputs and avoiding redundant steps.  
- **Error Handling**: If a tool fails, backtrack to verify prerequisites (e.g., missing `dictionary_attached` or unexpanded groups).  

This skill synthesizes all 20 sources into a structured, conditional workflow while preserving exceptions, precedence, and unresolved dependencies.