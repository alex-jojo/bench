---
name: dependency-r03-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `index_accounts` tool requires the `dictionary_attached` output to be present before it can be applied. Without this prerequisite, the tool fails with a "candidate_void" error, as observed in trajectory `R12`.  

**Observed Conditions:**  
- The `index_accounts` action was executed in trajectory `R12`, but it resulted in a `candidate_void` (irreversible failure), indicating a missing prerequisite.  
- The `dictionary_attached` output was not present in the worksheet at the time of the `index_accounts` call, as it was initially missing and not explicitly triggered.  

**Tested vs. Ruled-Out Possibilities:**  
- **Ruled Out:** Applying `index_accounts` without first calling `load_dictionary` (which attaches the account dictionary) is invalid. The trajectory confirms this, as the tool failed due to missing `dictionary_attached`.  
- **Untested:** Whether `index_accounts` can bypass the dictionary requirement (e.g., if the dictionary is implicitly available). However, the evidence definitively rules this out, as the tool’s failure was tied to the missing prerequisite.  

**Alternative Explanations Preserved:**  
- The `index_accounts` failure could also result from other unobserved errors (e.g., invalid input data), but the trajectory explicitly attributes the failure to the missing `dictionary_attached` output.  
- The `load_dictionary` tool was not called in this trajectory, leaving its necessity unverified in this instance.  

**Applicability:**  
This rule applies to workflows where `index_accounts` is used to build a batch index, ensuring `dictionary_attached` is explicitly generated via `load_dictionary` beforehand.
