---
name: dependency-r12-r19
description: |
  Provisional Skill: Dictionary Attachment Requirement
---

### Provisional Skill: Dictionary Attachment Requirement

**Observations:**  
- The work order requires the `dictionary_attached` output to complete the "Dictionary handoff" task.  
- In trajectory **R19**, publication failed (`publication_rejected`) despite completing `expand_period` and inspecting the worksheet. The `dictionary_attached` output was missing from `available_outputs` at publication time.  
- The `load_dictionary` tool is the only operation that produces `dictionary_attached`, which is required for task success.  

**Applicability:**  
- If the required output `dictionary_attached` is missing, the `load_dictionary` tool must be invoked before publication.  
- Publication will fail if `dictionary_attached` is not present, even if other steps (e.g., `expand_period`) are completed.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `load_dictionary` would succeed if executed, as the order was terminated after the failed publication.  
- Alternative prerequisites (e.g., dependencies for `load_dictionary`) are not tested in this case.  

**Action Rule:**  
When the deliverable requires `dictionary_attached` and it is absent from `available_outputs`, invoke `load_dictionary` before attempting publication.
