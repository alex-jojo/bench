

```markdown
# Skill: Comprehensive Workflow for Deliverable Generation

## Application Procedure
1. **Inspect** the worksheet to identify available outputs and required deliverables.
2. **Check prerequisites**: Ensure all required inputs (e.g., `dictionary_attached`, `store_expanded`) are present or generate them via appropriate tools.
3. **Execute required operations** in the correct sequence based on the target deliverable.
4. **Publish** the worksheet once the deliverable is complete.

## Conditional Rules
### 1. Direct Group Expansion
- **If** the required output is `store_expanded`, **apply** `expand_store` directly.  
  - *Evidence*: R01 confirms `expand_store` produces `store_expanded` without intermediate steps.  
  - *Exception*: If `store_totals` is required, use `aggregate` after `map_lines` (R07).  

- **If** the required output is `period_expanded`, **apply** `expand_period` directly.  
  - *Evidence*: R02 validates `expand_period` produces `period_expanded` standalone.  
  - *Exception*: If `store_expanded` is also needed, expand `store` first (R08).  

- **If** the required output is `account_expanded`, **apply** `expand_account` directly.  
  - *Evidence*: R03 confirms `expand_account` generates `account_expanded` without prior expansions.  
  - *Exception*: If `index_accounts` is required, expand `account` after `load_dictionary` (R04).  

### 2. Indexing and Mapping
- **If** the required output is `account_index`, **apply** `index_accounts` **after** `load_dictionary` (R04).  
  - *Evidence*: R04 shows `index_accounts` succeeds with `dictionary_attached` preloaded.  
  - *Exception*: If `map_lines` is required, ensure `account_expanded` is available (R05).  

- **If** the required output is `mapped_rows`, **apply** `map_lines` **after** `index_accounts` and `expand_account` (R05, R10).  
  - *Evidence*: R05 and R10 confirm `map_lines` requires `account_index` and `account_expanded`.  
  - *Exception*: If `source_rows` is already available (R20), skip `map_lines`.  

### 3. Aggregation and Publication
- **If** the required output is `store_totals`, **apply** `aggregate` **after** `map_lines` (R07).  
  - *Evidence*: R07 validates `aggregate` produces `store_totals` from `mapped_rows`.  
  - *Exception*: If `store_expanded` is sufficient, skip aggregation (R01).  

- **If** the required output is `dictionary_attached`, **apply** `load_dictionary` **only if** it is not already present (R09).  
  - *Evidence*: R14 rules out reapplying `load_dictionary` when `dictionary_attached` is preloaded.  

### 4. Avoid Redundant Operations
- **Never** apply a tool that produces an output already present in `available_outputs` (R14).  
- **Never** apply `aggregate` for deliverables requiring `mapped_rows` (R17).  

## Unresolved Cases
1. **Dependency Conflicts**:  
   - If `store_expanded` depends on `load_dictionary`, the `expand_store` rule (R01) may not apply (R13).  
   - If `index_accounts` fails without `map_lines`, the sequence (R12) may require additional steps.  

2. **Tool Order Ambiguity**:  
   - The order of `expand_store`/`expand_period` may affect `account_expanded` availability (R18).  
   - `expand_account` may require `load_dictionary` in some workflows (R12).  

3. **Irreversible Failures**:  
   - If `expand_period` fails after `load_dictionary` and `index_accounts` (R11), additional prerequisites (e.g., `source_rows`) may be required.  

4. **Generalization Limits**:  
   - The `expand_store` rule (R01) is instance-specific; other workflows may require `aggregate` (R07).  
   - The `map_lines` sequence (R05) may vary based on starting stock (R20).  

## Notes
- **Prerequisites**: Always verify `available_outputs` before applying tools (R14).  
- **Failure Handling**: A failed submission invalidates the current candidate but does not affect future workflows (R15).  
- **Optimization**: Use minimal steps (e.g., `expand_store` alone for `store_expanded`) to reduce work unit costs (R01).  
``` 

This skill synthesizes all 20 sources into executable rules, preserves exceptions, and highlights unresolved cases where conflicts or ambiguities exist. It prioritizes clarity, evidence-based steps, and instance-specific constraints.