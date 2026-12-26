---
name: dependency-r05-r19
description: |
  Provisional Skill: Dictionary Attachment Workflow
---

### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the target deliverable requires `dictionary_attached`, the `load_dictionary` tool **must** be used. This is the only tool that produces the required output.  

**Applicability**:  
- Observed in trajectory **R19** where the task was to "Hand off the worksheet with the correct account dictionary attached."  
- The `load_dictionary` tool was **not** called, and the publication failed, confirming that `dictionary_attached` was missing.  
- Other tools like `expand_store` (which produced `source_rows`) are irrelevant to dictionary attachment.  

**Unresolved Cases**:  
- No evidence confirms whether `load_dictionary` would succeed if called (e.g., whether prerequisites like a dictionary file were present).  
- The trajectory does not test alternative paths (e.g., calling `load_dictionary` first).  

**Evidence-Ruled-Out Possibilities**:  
- Using `expand_account`, `expand_period`, or `expand_store` to fulfill a `dictionary_attached` requirement is invalid. These tools only expose groups, not attach dictionaries.  

**Alternative Explanations**:  
- The failure in R19 could stem from missing prerequisites for `load_dictionary` (e.g., no dictionary file supplied), but this is untested.  
- The task might require prior steps (e.g., `index_accounts`) before `load_dictionary`, but this is not confirmed.  

**Key Takeaway**:  
Always prioritize `load_dictionary` for dictionary attachment tasks. Avoid expansion tools for this purpose.
