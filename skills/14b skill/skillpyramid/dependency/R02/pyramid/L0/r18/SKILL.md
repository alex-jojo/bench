---
name: dependency-r02-r18
description: |
  Provisional Skill: **Expand Account Group to Fulfill Required Output**
---

### Provisional Skill: **Expand Account Group to Fulfill Required Output**

**Supported Rule**:  
To meet the required deliverable of `account_expanded`, the `expand_account` tool must be applied. The trajectory shows that publication failed when `account_expanded` was missing from available outputs, even though `expand_period` and `expand_store` were executed. This establishes that the required output is explicitly tied to the `account_expanded` state, not other expansions.

**Applicability**:  
- **Required Output**: The work order explicitly demands `account_expanded` as the target.  
- **Prerequisite**: `expand_account` must be performed before publication, as other expansions (e.g., `expand_period`, `expand_store`) do not satisfy this requirement.  

**Observations from Trajectory R18**:  
- After inspecting the worksheet, the agent expanded `period` and `store` groups but **did not execute `expand_account`**.  
- Publication failed because `account_expanded` was not in `available_outputs`, confirming that this step is **necessary** for success.  

**Untested Possibility**:  
Whether `expand_account` alone would suffice if other expansions (e.g., `expand_period`, `expand_store`) were unnecessary for the deliverable.  

**Evidence-Ruled-Out Cases**:  
- Expanding non-account groups (e.g., `period`, `store`) **does not fulfill** the required `account_expanded` output.  
- Publication cannot succeed without `account_expanded` in `available_outputs` (trajectory R18).  

**Alternative Explanations**:  
- The work order might implicitly require additional steps (e.g., `map_lines` or `index_accounts`) alongside `expand_account`, but this trajectory does not test those dependencies.  
- The failure to publish could also stem from missing prerequisites for `expand_account` (e.g., unattached dictionary or incomplete index), though these are not confirmed here.  

**Action**:  
In future tasks, prioritize `expand_account` as the first step when `account_expanded` is the required output, unless evidence suggests otherwise.
