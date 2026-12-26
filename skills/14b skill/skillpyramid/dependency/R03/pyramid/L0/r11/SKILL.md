---
name: dependency-r03-r11
description: |
  Provisional Skill: Account Group Exposure Requirement
---

### Provisional Skill: Account Group Exposure Requirement

**Supported Rule**:  
The `expand_account` tool requires the account group to be *exposed* before it can be applied. In this case, attempting `expand_account` without ensuring the account group was exposed caused the operation to void the candidate, ending the order.

**Applicability**:  
- **Observations**: The trajectory shows that after loading the dictionary (`dictionary_attached`) and indexing accounts (`account_index`), the agent attempted `expand_account` but triggered a `candidate_void`. This implies the account group was not exposed at that time, making the operation invalid.  
- **Prerequisite Dependency**: The `expand_account` tool's description states it "opens an exposed account group," but the failure here suggests the group was not exposed, even after prior steps.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: The account group was not exposed at the time of the `expand_account` call. This is confirmed by the irreversible failure and voided candidate.  
- **Untested**: Whether other operations (e.g., `expand_store` or `expand_period`) could indirectly expose the account group, or if a missing prerequisite (e.g., incomplete dictionary mapping) prevented exposure.  

**Unresolved Cases**:  
- A single example cannot confirm that *all* failures of `expand_account` are due to unexposed groups. Alternative explanations (e.g., missing permissions, worksheet corruption) remain possible.  
- The trajectory does not clarify whether the account group was ever exposed during the task.  

**Cited Trajectory**:  
- **ID**: R11  
- **Key Observation**: `expand_account` caused `candidate_void` despite prior completion of `load_dictionary` and `index_accounts`, indicating exposure was not confirmed.  

**Actionable Insight**:  
Before applying `expand_account`, verify that the account group is exposed (e.g., via inspection or prior expansion steps). This avoids voiding the candidate and ensures compliance with the tool's prerequisites.
