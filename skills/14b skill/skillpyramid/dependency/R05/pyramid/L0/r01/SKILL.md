---
name: dependency-r05-r01
description: |
  Provisional Skill: Expand Account Group for Required Output
---

### Provisional Skill: Expand Account Group for Required Output

**Supported Rule**:  
When the required output is `account_expanded`, applying the `expand_account` tool is necessary to materialize the original source account codes on the worksheet. This action directly produces the required output and enables successful publication.

**Applicability**:  
- **Observations**: In trajectory R01, `expand_account` was applied, producing `account_expanded` and allowing publication. The task succeeded with this step, confirming its necessity.  
- **Evidence**: The `available_outputs` included `account_expanded` after `expand_account` was executed, and publication was accepted without further processing.  

**Unresolved Cases**:  
- **Untested Possibilities**: Whether other operations (e.g., `load_dictionary` or `index_accounts`) could also enable publication for this task.  
- **Ruled-Out Cases**: The need for `map_lines` or `aggregate` is excluded here, as their outputs (`mapped_rows`, `store_totals`) were not required for the deliverable.  

**Alternative Explanations**:  
- A single example (R01) cannot confirm that `expand_account` is *always* sufficient. Other scenarios might require additional steps (e.g., if `account_expanded` depends on prior dictionary attachment).  
- Reordering steps (e.g., inspecting before expanding) does not affect correctness but may optimize efficiency.  

**Trajectory Reference**:  
- R01: `expand_account` → `account_expanded` → `publish` (accepted).
