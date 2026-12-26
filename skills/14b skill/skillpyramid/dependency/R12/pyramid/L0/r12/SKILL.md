---
name: dependency-r12-r12
description: |
  Provisional Skill: Dictionary Attachment Precondition
---

### Provisional Skill: Dictionary Attachment Precondition

**Supported Rule**:  
To attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be used **only when the dictionary is already available** on the worksheet. The trajectory shows that attempting `load_dictionary` without the dictionary present voids the candidate, confirming this dependency.

**Applicability**:  
- **Required**: Verify dictionary availability via `inspect` before invoking `load_dictionary`.  
- **Evidence**: In trajectory **R12**, the `load_dictionary` call failed because the dictionary was not in the initial `starting_stock` or made available by prior steps.  

**Untested Possibility**:  
Whether `index_accounts` (producing `account_index`) is a prerequisite for `load_dictionary` remains unconfirmed. The trajectory did not attempt this sequence.  

**Unresolved Cases**:  
- No evidence confirms if the dictionary becomes available through other operations (e.g., `expand_account`).  
- The task’s "Hand off the worksheet with the correct account dictionary" may require the dictionary to be supplied externally, but this is not explicitly documented in the tool descriptions.  

**Observations from R12**:  
- `load_dictionary` failed irreversibly when called without the dictionary in `available_outputs`.  
- `inspect` revealed no prior dictionary attachment, confirming the missing prerequisite.  

**Conclusion**:  
Dictionary attachment depends on prior availability. Future tasks should prioritize verifying this condition before calling `load_dictionary`.
