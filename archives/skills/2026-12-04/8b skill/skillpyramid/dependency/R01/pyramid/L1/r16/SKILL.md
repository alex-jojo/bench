---
name: dependency-r01-r16
description: |
  Provisional Skill: **Dictionary Attachment as a Prerequisite for Mapping with Group Expansion**
---

### Provisional Skill: **Dictionary Attachment as a Prerequisite for Mapping with Group Expansion**

**Purpose**  
Ensure the account dictionary is attached before mapping lines, while reusing a standardized group expansion and publication workflow.

**When to Use**  
Use this skill when the deliverable requires mapping lines (`mapped_rows`) and the worksheet lacks the `dictionary_attached` output. It ensures dictionary attachment and delegates group expansion to a reusable skill.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand (e.g., `period`, `store`, or `account`) must be explicitly specified.  
- No pre-existing `dictionary_attached` output is available.  

**Workflow**  
1. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary, ensuring `dictionary_attached` is available.  
2. **Expand Group**: Reuse the standardized group expansion and publication workflow via:  
   ```text
   [reuse skill: expand-group-publish | when: expand period | provides: period_expanded]
   ```  
   (Replace `period` with `store` or `account` as needed for the target group.)  
3. **Map Lines**: Proceed with `map_lines` after ensuring `dictionary_attached` and the expanded group are available.  

**Verification**  
- Confirm `dictionary_attached` is present in `available_outputs`.  
- Validate the specified group (e.g., `period_expanded`) is expanded and the worksheet is published.  
- Ensure `map_lines` succeeds with `task_success`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported via `expand-group-publish`.  
- **No Redundancy**: Avoid calling `expand_*` tools directly if `expand-group-publish` is already used.  
- **Prerequisite Check**: Ensure `dictionary_attached` is generated before invoking `map_lines`.  

**Output**  
- `dictionary_attached` and the expanded group key (e.g., `period_expanded`) are available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
