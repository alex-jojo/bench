---
name: dependency-r01-r13
description: |
  Provisional Skill: Account Expansion Prerequisites
---

### Provisional Skill: Account Expansion Prerequisites

**Observations:**  
- The required output `account_expanded` is critical for the task, but attempting `expand_account` in trajectory R13 caused a `candidate_void` due to missing prerequisites.  
- The `expand_period` step succeeded, indicating that period expansion does not require prior steps beyond inspection.  
- The `account_index` is present in starting_stock, but `load_dictionary` (which produces `dictionary_attached`) was never invoked, suggesting a potential dependency untested in this case.  

**Established Rules:**  
- `expand_account` **must be applied only after** its prerequisites are satisfied. The evidence rules out applying it without these conditions, as seen in R13 (step 4).  
- `expand_period` can be safely applied early in the workflow without prior dependencies.  

**Untested Possibilities:**  
- Whether `load_dictionary` (to attach the account dictionary) is a prerequisite for `expand_account`. The trajectory does not test this, as `dictionary_attached` was never produced.  
- Whether `map_lines` or `aggregate` are required before `expand_account`, though these are unrelated to the account group expansion itself.  

**Alternative Explanations:**  
- The failure in R13 might stem from an incomplete worksheet state (e.g., missing `source_rows` or unmapped data), not solely from missing prerequisites for `expand_account`.  
- The task could succeed if `load_dictionary` is executed before `expand_account`, but this remains unverified.  

**Applicability:**  
- Always inspect available outputs and prerequisites before applying `expand_account`.  
- Avoid assuming `expand_account` can be applied directly after `expand_period` without verifying dependencies.  

**Unresolved Cases:**  
- Whether `dictionary_attached` is required for `expand_account` (not tested in R13).  
- Whether other operations (e.g., `map_lines`) indirectly affect `expand_account`'s prerequisites.  

**Trajectory Reference:**  
- R13: `expand_account` failed with `candidate_void` due to missing prerequisites, despite `account_index` being present.
