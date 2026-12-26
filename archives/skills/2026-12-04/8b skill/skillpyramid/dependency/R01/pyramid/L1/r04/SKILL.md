---
name: dependency-r01-r04
description: |
  Skill: Dictionary Attachment with Group Expansion Reuse
---

### Skill: Dictionary Attachment with Group Expansion Reuse  
**Purpose**  
Attach the dictionary to the worksheet when the deliverable is `dictionary_attached`, leveraging reusable group expansion logic via `expand-group-publish` when necessary.  

**When to Use**  
Use this skill when the task requires `dictionary_attached` and the worksheet contains `base_worksheet` and `account_index`. If group expansion (e.g., `period`, `store`, or `account`) is also needed, delegate to `expand-group-publish` for the shared expansion and publication logic.  

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The `account_index` must be present to validate dictionary attachment.  
- If group expansion is required, the group type (e.g., `period`, `store`, or `account`) must be specified.  

**Workflow**  
1. **Check for Group Expansion Needs**: If the deliverable requires group expansion (e.g., `period_expanded`, `store_expanded`, or `account_expanded`), reuse `[reuse skill: expand-group-publish | when: group expansion needed | provides: expanded group]` to handle the expansion and publication.  
2. **Load Dictionary**: If no group expansion is needed, apply `load_dictionary` to attach the dictionary.  
3. **Publish**: Immediately publish the worksheet once `dictionary_attached` is confirmed, or after group expansion via `expand-group-publish`.  

**Verification**  
- Confirm `dictionary_attached` is in `available_outputs` or the expanded group key (e.g., `period_expanded`) is present.  
- Validate publication success with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Expansion Dependency**: If group expansion is required, `expand-group-publish` must be explicitly triggered.  
- **No Redundancy**: Ensure group expansion is not already present in `available_outputs` to avoid conflicts.  
- **Prerequisite Check**: Verify `base_worksheet` and `account_index` are available before proceeding.  

**Output**  
- The `dictionary_attached` output is available in `available_outputs` if no group expansion is needed.  
- The expanded group key (e.g., `period_expanded`) is available if group expansion is delegated to `expand-group-publish`.  
- The worksheet is published, fulfilling the deliverable.
