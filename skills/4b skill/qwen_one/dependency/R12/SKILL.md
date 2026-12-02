

```markdown
# Reusable Skill: Expand Groups and Process Outputs for Work Order Completion

## Supported Rules
1. **Expand Required Groups in Order**:  
   - Expand `account` first, then `store`, then `period` if needed for grouping.  
   - Example: `expand_account` → `expand_store` → `expand_period` for period_expanded (R03).  

2. **Perform Prerequisite Processing**:  
   - Load `dictionary_attached` before `map_lines` (R05, R10).  
   - Use `index_accounts` before `map_lines` (R09, R06).  
   - Aggregate after mapping lines for `store_totals` (R07).  

3. **Publish Once Required Output is Achieved**:  
   - Publish only after all prerequisites are met (e.g., `account_expanded` in R01, `mapped_rows` in R05).  

## Applicability
- **Group Expansions**: Use `expand_account`, `expand_store`, or `expand_period` based on the required output.  
- **Processing Tools**: Apply `load_dictionary`, `index_accounts`, or `map_lines` before publishing.  
- **Aggregation**: Use `aggregate` for totals (e.g., `store_totals` in R07).  

## Unresolved Cases
- **Order Sensitivity**:  
  - Failed in R13 (expand_period before account) → Must expand account first.  
  - Failed in R11 (expand_store before dictionary) → Load dictionary first.  
- **Multiple Prerequisites**: Some workflows require sequential steps (e.g., `index_accounts` → `load_dictionary` → `map_lines` in R06).  

## Trajectory Examples
- **R01**: `expand_account` → `publish` (account_expanded).  
- **R03**: `expand_account` → `expand_store` → `expand_period` → `publish` (period_expanded).  
- **R05**: `load_dictionary` → `expand_period` → `map_lines` → `publish` (mapped_rows).  
- **R07**: `load_dictionary` → `map_lines` → `aggregate` → `publish` (store_totals).  

## Notes
- **Failure Patterns**: Invalid order of operations (e.g., expanding without prerequisites) or missing tools (e.g., `load_dictionary` in R11) lead to publication rejection.  
- **Efficiency**: Minimize calls by reusing outputs (e.g., `store_expanded` in R02).  
```