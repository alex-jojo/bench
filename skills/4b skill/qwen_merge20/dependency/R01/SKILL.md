

```markdown
# Work Order Processing Skill: Period, Store, Account, and Dictionary Expansion

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and prerequisites.
2. **Apply required expansion tools** in the correct order to generate necessary outputs:
   - For **period_expanded**: Use `expand_period`.
   - For **store_expanded**: Use `expand_store`.
   - For **account_expanded**: Use `expand_account`.
   - For **dictionary_attached**: Use `load_dictionary`.
3. **Apply mapping or aggregation tools** as needed based on deliverable requirements:
   - For **mapped_rows**: Use `map_lines` after `load_dictionary` and `expand_account`.
   - For **store_totals**: Use `aggregate` after `map_lines` and `load_dictionary`.
4. **Publish** the worksheet only when all required outputs are present and the deliverable is met.

## Conditional Rules
- **Period Expansion**:  
  - **Required**: `expand_period` must be used to generate `period_expanded` for deliverables requiring period grouping.  
  - **Failure**: Skipping `expand_period` voids the candidate if `period_expanded` is needed (e.g., in R01, R07).

- **Store Expansion**:  
  - **Required**: `expand_store` must be used to generate `store_expanded` for deliverables requiring store grouping.  
  - **Dependency**: Cannot be applied without `account_expanded` (R11).

- **Account Expansion**:  
  - **Required**: `expand_account` must be used to generate `account_expanded` for deliverables requiring account grouping.  
  - **Dependency**: Cannot be applied without `dictionary_attached` (R13).

- **Dictionary Attachment**:  
  - **Required**: `load_dictionary` must be used to generate `dictionary_attached` for deliverables requiring dictionary linkage.  
  - **Failure**: Skipping `load_dictionary` voids the candidate if `dictionary_attached` is needed (R12, R19).

- **Mapping Lines**:  
  - **Required**: `map_lines` must be used to generate `mapped_rows` for deliverables requiring reporting-line detail.  
  - **Prerequisites**: `load_dictionary` and `expand_account` must be applied before `map_lines` (R05, R06).

- **Aggregation**:  
  - **Required**: `aggregate` must be used to generate `store_totals` for deliverables requiring store-level totals.  
  - **Prerequisites**: `map_lines` and `load_dictionary` must be applied before `aggregate` (R07).

- **Indexing Accounts**:  
  - **Required**: `index_accounts` must be used to generate `account_index` for deliverables requiring account indexing.  
  - **Prerequisites**: `expand_account` and `load_dictionary` must be applied before `index_accounts` (R09).

## Resolved Cases
- **Period/Store/Account Expansion**:  
  - `expand_period`, `expand_store`, and `expand_account` are required for deliverables needing their respective expanded outputs (R01, R02, R03, R07, R08).
- **Dictionary Attachment**:  
  - `load_dictionary` is required for deliverables needing `dictionary_attached` (R04, R12, R19).
- **Mapping/Aggregation**:  
  - `map_lines` is required for `mapped_rows`, and `aggregate` is required for `store_totals` (R05, R07).

## Unresolved Cases
- **Alternative Paths**:  
  - Could `expand_store` or `expand_period` be used to indirectly generate store or period keys without explicit expansion (R01, R02)?  
  - Could `expand_account` or `index_accounts` be used to indirectly generate `account_expanded` or `account_index` (R03, R09)?  
- **Order Dependency**:  
  - Is `expand_account` strictly required before `expand_store` (R11)?  
  - Can `map_lines` be applied without `source_rows` (R15)?  
- **Tool Conflicts**:  
  - Could `aggregate` be used for deliverables requiring `mapped_rows` (R05)?  
  - Could `index_accounts` replace `map_lines` for reporting-line detail (R06)?  

## Final Notes
- **Publication**: Only publish when all required outputs are present and the worksheet meets the deliverable criteria.  
- **Failure Handling**: A failed submission (e.g., missing `period_expanded`, `store_expanded`, or `dictionary_attached`) voids the candidate and ends the order.  
- **Efficiency**: Use the fewest calls to complete the task, reusing existing outputs where possible.
```