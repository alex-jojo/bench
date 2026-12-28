---
name: dependency-r11-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**"Mapping lines requires the presence of an account index."**  

**Observations Establish:**  
- The `map_lines` tool failed in trajectory `R16` due to a "candidate_void" status, which is triggered by missing prerequisites.  
- The required prerequisite for `map_lines` is `account_index`, which was not generated in this trajectory.  
- The `account_index` was part of the initially missing outputs, and no step in the trajectory executed `index_accounts` (the tool that produces it).  

**Tested Possibility:**  
- The failure of `map_lines` in `R16` confirms that `account_index` is a mandatory prerequisite for mapping.  

**Untested Possibility:**  
- Other unmet prerequisites (e.g., missing `source_rows` or `dictionary_attached`) could have caused the failure, but the observation explicitly states the failure was due to a "candidate_void," which aligns with the tool's documented behavior of voiding candidates for missing prerequisites.  

**Alternative Explanations:**  
- The failure could also result from a conflict between `map_lines` and other operations (e.g., `aggregate`), but the trajectory shows `aggregate` was not used, and the failure occurred during `map_lines`.  
- The absence of `account_index` is the only documented cause for the void, as per the tool's rules.  

**Applicability:**  
- This rule applies to any use of `map_lines` when `account_index` is not present, as confirmed by the trajectory.  
- It resolves the unresolved case in `R16` by identifying the missing prerequisite.  

**Citation:**  
- Trajectory `R16`, step 4: `map_lines` failed with "candidate_void" after `account_index` was not generated.  
- Tool `map_lines` description: "Assign a reporting line to each original posting."  
- Tool `index_accounts` produces `account_index`, which was not executed in this trajectory.
