---
name: dependency-r06-r14
description: |
  Provisional Skill: Dictionary Attachment Precondition
---

### Provisional Skill: Dictionary Attachment Precondition

**Observations:**  
In trajectory R14, attempting `load_dictionary` after `expand_account` caused irreversible voiding of the candidate. The starting_stock already included `dictionary_attached`, indicating the dictionary was preloaded. The system rejected the redundant `load_dictionary` call, confirming that **reapplying an operation when its output is already present in starting_stock voids the candidate**.

**Established Rules:**  
- **Invalid Operation:** Applying `load_dictionary` when `dictionary_attached` is already in starting_stock is invalid and voids the candidate.  
- **Prerequisite Check:** Operations like `load_dictionary` must be skipped if their output is already present to avoid voiding the candidate.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Redundant `load_dictionary` calls are invalid when `dictionary_attached` is preloaded.  
- **Untested:** Whether other operations (e.g., `expand_period`, `map_lines`) could resolve the missing `source_rows` requirement without triggering voids.  

**Alternative Explanations Preserved:**  
The failure may also stem from incomplete processing steps (e.g., missing `map_lines` to generate `mapped_rows`), but the immediate void was caused by the redundant `load_dictionary` call. Further testing is needed to confirm if alternative paths (e.g., skipping `load_dictionary`) could achieve the deliverable.  

**Applicability:**  
This rule applies to any operation whose output is already present in starting_stock. Always verify availability before invoking such tools.
