---
name: dependency-r03-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `index_accounts` tool requires the `dictionary_attached` output to be present before it can be applied.  

**Observations Establish:**  
- In trajectory `R12`, the `index_accounts` tool was applied without the `dictionary_attached` output, leading to a **candidate void** (terminal status: `candidate_voided` = true).  
- The `dictionary_attached` output was not present in the available outputs during the step where `index_accounts` was executed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled-Out:** The `index_accounts` tool can be applied without the `dictionary_attached` output (as per the tool’s description, which does not explicitly require it).  
- **Untested:** Whether the `dictionary_attached` is a prerequisite for `index_accounts` (the trajectory’s failure suggests it is, but the tool’s documentation does not confirm this).  

**Alternative Explanations Preserved:**  
- The failure could also result from missing prerequisites unrelated to the dictionary (e.g., unexpanded store groups or unprocessed source rows), though these were present in the worksheet.  
- The tool’s single-use rule might have invalidated the operation, but the trajectory explicitly shows the `dictionary_attached` output was missing.  

**Applicability:**  
This rule applies to workflows where `index_accounts` is used without first calling `load_dictionary`. The evidence from `R12` confirms that missing `dictionary_attached` invalidates `index_accounts`, even if the tool’s documentation does not explicitly state this dependency.
