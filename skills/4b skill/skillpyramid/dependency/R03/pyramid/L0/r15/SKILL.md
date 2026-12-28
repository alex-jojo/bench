---
name: dependency-r03-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**"map_lines" requires "source_rows" to be present for successful execution.**  

**Observations establish:**  
- The trajectory ends with a failure after attempting `map_lines`, which voids the candidate and ends the order.  
- The available outputs at the time of `map_lines` execution include `account_index`, `account_expanded`, `store_expanded`, and `dictionary_attached`, but **not "source_rows"** (a prerequisite for `map_lines` as implied by the tool's purpose).  
- The failure is irreversible, confirming that `map_lines` cannot proceed without "source_rows".  

**Untested possibility:**  
- Could "source_rows" be generated implicitly via another tool (e.g., `aggregate` or `expand_store`)?  

**Evidence rules out:**  
- The possibility of successfully applying `map_lines` without "source_rows" (as the tool's execution resulted in a voided candidate).  

**Alternative explanation:**  
- "source_rows" might be available through an unexplored path (e.g., a missing prerequisite or alternative tool), but the trajectory’s observations do not confirm this. The failure suggests "source_rows" are missing, but the system’s design allows for untested dependencies.  

**Applicability:**  
- This rule applies to work orders requiring `map_lines` where "source_rows" are not explicitly provided in the starting stock or available outputs.
