---
name: dependency-r01-r12
description: |
  Skill: Dictionary Attachment Prerequisite
---

### Skill: Dictionary Attachment Prerequisite

**Supported Rule**:  
Attaching the account dictionary (`dictionary_attached`) requires first building the account index (`account_index`) using `index_accounts`. This step ensures the mapping between source accounts and supplier keys is established before the dictionary can be applied.

**Applicability**:  
- **Required for**: Any task where `dictionary_attached` is the target output.  
- **Prerequisite Check**: If `account_index` is not present in `available_outputs`, `load_dictionary` will fail (as observed in trajectory **R12**, step 4).  

**Unresolved Cases**:  
- The public interface does not explicitly document `index_accounts` as a prerequisite for `load_dictionary`. Alternative explanations (e.g., dictionary attachment being independent of indexing) are possible but ruled out by the failure in **R12**.  

**Observations from R12**:  
- `load_dictionary` caused a `candidate_void` when attempted without prior `index_accounts` execution.  
- `account_index` was not in `available_outputs` at the time of the failed call.  

**Actionable Insight**:  
Always invoke `index_accounts` before `load_dictionary` when `dictionary_attached` is required. This avoids irreversible voiding of the candidate and ensures compliance with implicit dependencies.
