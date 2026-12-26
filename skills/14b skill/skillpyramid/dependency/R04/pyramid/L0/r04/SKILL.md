---
name: dependency-r04-r04
description: |
  Skill: Dictionary Attachment Workflow
---

### Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required deliverable is to attach an account dictionary (`dictionary_attached`), use the `load_dictionary` tool immediately after inspection to fulfill the output. This is confirmed by trajectory **R04**, where `load_dictionary` successfully added `dictionary_attached` to available outputs, enabling publication.

**Applicability**:  
- **Prerequisite**: The worksheet must lack `dictionary_attached` in starting_stock (as in R04).  
- **Action**: Call `load_dictionary` without prior expansions or mappings, as these steps were unnecessary here.  
- **Validation**: Confirm `dictionary_attached` appears in available_outputs post-execution before publishing.

**Unresolved Cases**:  
- **Untested Possibility**: If the dictionary requires prior expansions (e.g., `expand_account`), but R04 shows this is not required here.  
- **Evidence-Ruled-Out**: Tools like `map_lines` or `aggregate` are irrelevant for dictionary attachment tasks, as their outputs (`mapped_rows`, `store_totals`) were not needed in R04.  

**Trajectory Reference**:  
- **R04**: `load_dictionary` (Step 2) completed `dictionary_attached`, enabling successful publication (Step 4).
