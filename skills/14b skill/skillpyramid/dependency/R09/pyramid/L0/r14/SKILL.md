---
name: dependency-r09-r14
description: |
  Provisional Skill: Avoid Reapplying Preexisting Outputs
---

### Provisional Skill: Avoid Reapplying Preexisting Outputs

**Supported Rule**:  
If an output is already present in `starting_stock`, reapplying its generation via processing (e.g., `index_accounts` for `account_index`) voids the candidate and ends the order. This is evidenced by **trajectory R14**, where `index_accounts` failed after `account_index` was already in `starting_stock`, causing irreversible failure.

**Applicability**:  
This rule applies when any tool is used to generate an output that is already explicitly listed in `starting_stock`. The system treats such outputs as precommitted, and reprocessing them is invalid.

**Unresolved Cases**:  
- Whether other operations (e.g., `expand_account`, `map_lines`) might also fail if their prerequisites are implicitly satisfied but not explicitly listed in `starting_stock`.  
- Whether `index_accounts` could succeed if `account_index` was generated dynamically during the order (not preloaded).  

**Observations from R14**:  
- `account_index` was in `starting_stock`, but `index_accounts` was applied anyway, leading to void.  
- `expand_store` succeeded, adding `store_expanded`, but this did not prevent the later failure.  

**Alternative Explanations**:  
- The `index_accounts` failure might have been due to missing prerequisites (e.g., unexpanded groups or unmapped rows), but the evidence only confirms the preexisting `account_index` as the direct cause.  

**Actionable Insight**:  
Always check `starting_stock` before applying tools that generate outputs listed there. Prioritize operations that fill missing outputs (e.g., `map_lines` for `mapped_rows`) over redundant ones.
