---
name: dependency-r06-r03
description: |
  Provisional Skill: Store Expansion for Store Key Materialization
---

### Provisional Skill: Store Expansion for Store Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "Hand off the worksheet with the store key materialized on its records"), expanding the store group directly via `expand_store` satisfies the target output. This is confirmed by trajectory **R03**, where `expand_store` produced `store_expanded` in Step 3, enabling successful publication in Step 4.

**Applicability**:  
This rule applies when the target output is explicitly `store_expanded` and no prior processing (e.g., mapping or aggregation) is required. The trajectory shows that expanding the store group directly fulfilled the deliverable without intermediate steps.

**Unresolved Cases**:  
- **Untested Possibility**: Could `store_expanded` require prior operations like `map_lines` or `aggregate` in other scenarios? (Not ruled out here, as the trajectory did not test this.)  
- **Evidence-Ruled-Out Case**: No need to call `expand_account` or `expand_period` when the deliverable is strictly `store_expanded` (as seen in R03, where these expansions were performed but not required for the final output).  

**Note**: A single trajectory cannot establish universal rules. This skill is provisional and context-dependent. Alternative workflows (e.g., involving `map_lines` or `aggregate`) remain plausible in untested scenarios.  

**Cited Trajectory**: R03 (Steps 1–4).
