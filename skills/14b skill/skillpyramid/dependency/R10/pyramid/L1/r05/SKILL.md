---
name: dependency-r10-r05
description: |
  Provisional Skill: Indexing, Expanding, and Mapping for Reporting-Line Assignment
---

### Provisional Skill: Indexing, Expanding, and Mapping for Reporting-Line Assignment

**Supported Rules:**  
- To deliver `mapped_rows` (reporting-line detail), **`index_accounts`** must first be executed to link source accounts to supplier records.  
- **`expand_account`** is required to expose `source_rows`, a prerequisite for **`map_lines`**.  
- **`map_lines`** directly produces the required `mapped_rows` output.  
- Publication succeeds only after all dependencies are satisfied and `mapped_rows` is available.  

**Applicability:**  
This sequence applies when the target deliverable explicitly requires assigning reporting lines to source accounts, and the starting stock includes `dictionary_attached` but not `source_rows` or `mapped_rows`.  

**Unresolved Cases:**  
- Whether `load_dictionary` is required before `index_accounts` (not tested here, as `dictionary_attached` was in starting_stock).  
- Alternative paths if `source_rows` were already available without `expand_account`.  

**Evidence from Trajectory R05:**  
- `index_accounts` → `account_index` (necessary for mapping).  
- `expand_account` → `source_rows` (prerequisite for `map_lines`).  
- `map_lines` → `mapped_rows` (directly satisfies the deliverable).  
- Publication succeeded after all steps, confirming the workflow.  

**Untested Possibility:**  
- Could `expand_store` or `aggregate` be skipped if the deliverable does not require store-level totals? (Not ruled out here.)  

**Ruled Out by Evidence:**  
- Skipping `index_accounts` or `expand_account` would leave `source_rows` or `account_index` missing, blocking `map_lines` (as seen in the trajectory's step-by-step success).

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: before executing index_accounts, expand_account, or map_lines | provides: validation of prerequisites for processing steps]
2. Execute **`index_accounts`** to produce `account_index` (required for mapping).  
3. Execute **`expand_account`** to expose `source_rows` (prerequisite for `map_lines`).  
4. Execute **`map_lines`** to generate `mapped_rows` (direct deliverable output).  
5. Confirm `mapped_rows` is available before publication.
