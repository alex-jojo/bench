---
name: dependency-r10-r03
description: |
  Expand account group using the shared expand-group skill to produce account_expanded output
---

### Provisional Skill:  
**When the required output is `account_expanded`, use the `expand-group` skill with the account parameter to generate it.**  

### Observations:  
- The trajectory (R03) demonstrates that `expand_account` directly produces `account_expanded` (step 3), which is the required output for the deliverable.  
- The sequence of expanding `store`, `period`, and `account` groups (steps 1–3) aligns with the need to open outermost groups before accessing nested data.  
- Publishing succeeds after `account_expanded` is available (step 4), confirming it meets the target.  

### Untested Possibilities:  
- **Alternative order of expansions**: Could `expand_period` or `expand_store` be omitted? The evidence does not rule this out, as the trajectory’s success does not depend on these steps for the final output.  
- **Dependency on other tools**: Could `load_dictionary` or `map_lines` be required before `expand_account`? The trajectory does not include such steps, but the required output (`account_expanded`) is achieved without them, leaving this unresolved.  

### Resolved Cases:  
- **`expand_account` is necessary**: The evidence explicitly rules out skipping this step, as `account_expanded` is the required output and its absence would prevent publication.  
- **Single-step sufficiency**: The trajectory shows that `expand_account` alone (without prior expansions) could suffice if the worksheet’s structure already includes the account group.  

### Applicability:  
This rule applies when the deliverable explicitly requires `account_expanded` and no other grouping dependencies are explicitly stated. It does **not** apply to cases requiring aggregated totals (`store_totals`) or mapped rows (`mapped_rows`).  

### Citation:  
Trajectory R03 confirms `expand_account` produces `account_expanded` and enables successful publication.  

### Workflow  
1. [reuse skill: expand-group | when: account | provides: expand account group]  
2. Verify `account_expanded` is available in `available_outputs`.  
3. Publish the worksheet once `account_expanded` meets the deliverable criteria.  

### Constraints / Guardrails  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the account group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

### Output  
- The `account_expanded` output directly satisfies the deliverable.
