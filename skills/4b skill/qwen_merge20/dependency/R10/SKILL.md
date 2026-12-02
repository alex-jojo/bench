

```markdown
# Skill: Work Order Execution for Deliverable

## Application Procedure
1. **Expand Groups**: Begin by expanding the store, period, and account groups if required by the deliverable. This ensures access to grouping keys like `store_expanded`, `period_expanded`, and `account_expanded`.
2. **Index Accounts**: If the deliverable requires an account index (e.g., `account_index`), apply `index_accounts` after `store_expanded` is available.
3. **Map Lines**: If the deliverable requires mapping source accounts to reporting lines (e.g., `mapped_rows`), apply `map_lines` after `account_expanded` and `account_index` are available.
4. **Aggregate**: If the deliverable is `store_totals`, apply `aggregate` after `mapped_rows` are generated.
5. **Publish**: Publish when the worksheet contains the required output (e.g., `store_expanded`, `mapped_rows`, or `store_totals`).

## Conditional Rules
- **Expand Store**:  
  - **Applies**: If the deliverable requires `store_expanded` (e.g., "Store close schedule").  
  - **Output**: `store_expanded`.  
  - **Failure**: If the store group is not exposed, `expand_store` voids the candidate.

- **Expand Period**:  
  - **Applies**: If the deliverable requires `period_expanded` (e.g., "Period-specific analysis").  
  - **Output**: `period_expanded`.  
  - **Failure**: If the period group is not exposed, `expand_period` voids the candidate.

- **Expand Account**:  
  - **Applies**: If the deliverable requires `account_expanded` (e.g., "Account handoff").  
  - **Output**: `account_expanded`.  
  - **Failure**: If the account group is not exposed, `expand_account` voids the candidate.

- **Index Accounts**:  
  - **Applies**: If the deliverable requires `account_index` (e.g., "Batch account index").  
  - **Prerequisite**: `store_expanded` must be available.  
  - **Output**: `account_index`.  
  - **Failure**: If `store_expanded` is missing, `index_accounts` voids the candidate.

- **Map Lines**:  
  - **Applies**: If the deliverable requires `mapped_rows` (e.g., "Reporting line assignment").  
  - **Prerequisites**: `account_expanded` and `account_index` must be available.  
  - **Output**: `mapped_rows`.  
  - **Failure**: If `source_rows` is missing, `map_lines` voids the candidate.

- **Aggregate**:  
  - **Applies**: If the deliverable is `store_totals` (e.g., "Totals per period, store, and reporting line").  
  - **Prerequisite**: `mapped_rows` must be available.  
  - **Output**: `store_totals`.  
  - **Failure**: If `mapped_rows` is missing, `aggregate` voids the candidate.

- **Load Dictionary**:  
  - **Applies**: If the deliverable requires `dictionary_attached` (e.g., "Account dictionary attachment").  
  - **Prerequisite**: `account_expanded` must be available.  
  - **Output**: `dictionary_attached`.  
  - **Failure**: If `account_expanded` is missing, `load_dictionary` voids the candidate.

## Unresolved Cases
- **Alternative Paths**:  
  - Can `expand_account` or `expand_period` be used to indirectly generate `account_expanded` or `period_expanded` without explicit expansion?  
  - Can `map_lines` or `aggregate` replace the need for `expand_store`, `expand_period`, or `expand_account` in certain workflows?  

- **Output Conflicts**:  
  - Is `store_expanded` equivalent to `store_totals` for the "Store close schedule" deliverable?  
  - Can `mapped_rows` be used as a substitute for `store_totals` in other contexts?  

- **Tool Dependencies**:  
  - Does `load_dictionary` require `dictionary_attached` to be already present in the starting stock?  
  - Are there scenarios where `map_lines` can be applied without `index_accounts` or `expand_account`?  

- **Failure Handling**:  
  - If `expand_store` fails (e.g., due to unexposed store group), is there an alternative tool to generate `store_expanded`?  
  - If `map_lines` fails (e.g., due to missing `source_rows`), is there a fallback method to generate `mapped_rows`?  

## Notes
- **Order Sensitivity**: Tools like `expand_period` must precede `expand_account` to ensure period-group context is available for account expansion.  
- **Single-Use Constraints**: Once a tool is applied (e.g., `expand_store`), its output is fixed and cannot be reprocessed.  
- **Publication Requirements**: Publication is valid only when the worksheet contains the exact deliverable output (e.g., `store_expanded`, `mapped_rows`, or `store_totals`).  
- **Resource Availability**: Starting stock includes `dictionary_attached`, `period_expanded`, and `store_expanded` for certain workflows, reducing the need for explicit expansion.  

This skill synthesizes the observed patterns from 20 instances, prioritizing clarity, conditionality, and unresolved ambiguities.
```