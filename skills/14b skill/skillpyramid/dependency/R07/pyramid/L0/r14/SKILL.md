---
name: dependency-r07-r14
description: |
  Provisional Skill: **Prerequisite Order for Dictionary Attachment**
---

### Provisional Skill: **Prerequisite Order for Dictionary Attachment**

**Observations:**  
In trajectory R14, attempting `load_dictionary` immediately after inspecting and expanding the period group caused the candidate to be voided. The system's feedback indicates that this step violated a dependency chain, as `load_dictionary` likely required prior expansions (e.g., `expand_account` or `expand_store`) or mapping steps to be completed first. The starting_stock already included `dictionary_attached`, suggesting redundancy in the action, but the system treated it as invalid due to missing prerequisites.

**Supported Rules:**  
- **Untested Possibility:** If `load_dictionary` were deferred until after expanding account/store groups and mapping lines, it might succeed.  
- **Evidence-Ruled-Out Case:** Applying `load_dictionary` without completing prior expansions or mapping steps is invalid in this context.  

**Unresolved Cases:**  
- Whether `load_dictionary` could be valid in workflows without prior expansions (e.g., if the dictionary is self-contained).  
- If `dictionary_attached` in starting_stock is sufficient to bypass `load_dictionary`, but the system still enforces sequential dependencies.  

**Applicability:**  
This skill applies to tasks requiring dictionary attachment after group expansions. Avoid `load_dictionary` until after `expand_account`, `expand_store`, or `map_lines` are completed.  

**Cited Trajectory:** R14 (step 4: `load_dictionary` voided the candidate).
