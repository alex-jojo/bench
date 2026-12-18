---
name: dependency-r06-r13
description: |
  Provisional Skill: **Group Expansion Order and Prerequisite Validation**
---

### Provisional Skill: **Group Expansion Order and Prerequisite Validation**

**Supported Rules:**  
1. **Expand groups only after prerequisite outputs are available.**  
   - Example: Expanding `store_expanded` requires prior completion of `account_expanded` and other dependencies (e.g., `dictionary_attached`).  
   - *Observation:* In trajectory R13, expanding `store_expanded` failed immediately after `account_expanded` was completed, suggesting missing prerequisites (e.g., `account_index`, `mapped_rows`) or incorrect expansion order.  

2. **Expand outermost groups first.**  
   - *Observation:* The tool description states expansions open only the outermost remaining group. If `store` was not the outermost group after `account_expanded`, attempting to expand it prematurely voided the candidate.  

3. **Avoid premature expansion without inspecting available outputs.**  
   - *Observation:* The trajectory included an `inspect` step after `expand_account`, but the `expand_store` step was attempted without verifying if `store` was the outermost group.  

**Unresolved Cases:**  
- **Dependency chain ambiguity:** The exact prerequisites for `store_expanded` (e.g., `account_index`, `map_lines`) are unclear.  
- **Order of expansions:** The correct sequence (e.g., `expand_account` → `expand_period` → `expand_store`) is not definitively established by this single example.  

**Caveats:**  
- A single failure (R13) does not confirm a universal "never" rule. For instance, `expand_store` might succeed in other contexts if prerequisites are met.  
- Alternative explanations (e.g., resource limits, tool-specific constraints) could also explain the void.  

**Applicability:**  
Use this skill when expanding groups to ensure prerequisites are met and the group is the outermost remaining. Reinspect available outputs before critical expansions.  

**Cited Evidence:**  
- Trajectory R13: `expand_store` failed after `account_expanded` was completed, voiding the candidate.  
- Tool descriptions: Expansions target outermost groups; prerequisites are required for valid processing.
