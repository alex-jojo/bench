---
name: dependency-r12-r14
description: |
  Provisional Skill: Avoid Redundant Indexing When Precondition Outputs Are Already Available
---

### Provisional Skill: Avoid Redundant Indexing When Precondition Outputs Are Already Available

**Supported Rules:**  
- If `account_index` is present in `starting_stock`, invoking `index_accounts` is unnecessary and voids the candidate.  
- Observed in trajectory **R14**: After `expand_account` produced `account_expanded`, calling `index_accounts` triggered a void because `account_index` was already available from `starting_stock`.  

**Applicability:**  
- Always check `available_outputs` before applying tools that generate outputs already present in `starting_stock` or previously produced.  
- The failure in **R14** confirms that reusing existing `account_index` (from `starting_stock`) avoids redundant processing and prevents voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out**: Using `index_accounts` when `account_index` is already available (as in **R14**) is invalid.  
- **Untested**: Whether `map_lines` or `expand_period`/`expand_store` are required to generate `source_rows` (the target output) remains unresolved.  

**Alternative Explanations:**  
- The correct path may involve expanding `period` or `store` groups first, then mapping lines to produce `mapped_rows`, which could feed into `source_rows`. However, **R14** did not test this sequence.  

**Cited Evidence:**  
- Trajectory **R14** step 4: `index_accounts` caused `candidate_voided: true` after `account_index` was already in `starting_stock`.  
- `available_outputs` in step 1 included `account_index`, confirming its presence before the failed operation.
