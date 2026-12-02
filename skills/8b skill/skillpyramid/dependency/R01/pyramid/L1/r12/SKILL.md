---
name: dependency-r01-r12
description: |
  Provisional Skill: Dictionary Attachment Timing and Dependencies with Group Expansion
---

### Provisional Skill: Dictionary Attachment Timing and Dependencies with Group Expansion

**Purpose**  
Ensure the dictionary is attached before group expansions and validate that expansions do not void critical operations like dictionary loading.

**When to Use**  
Use this skill when the deliverable requires attaching a dictionary and expanding groups (period, store, or account). It ensures proper sequencing to avoid voiding the worksheet.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The dictionary must be explicitly attached via `load_dictionary` before group expansions.  
- No prior expansions of `period`, `store`, or `account` should exist in `available_outputs`.  

**Workflow**  
1. **Load Dictionary**: Apply `load_dictionary` to attach the dictionary to the workbook.  
2. **Expand Groups**: Use `[reuse skill: expand-group-publish | when: expand period/store/account | provides: group expansion and publication]` to expand the required group(s) and publish the worksheet.  
3. **Verify Availability**: Confirm the expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is in `available_outputs` and publication succeeds with `task_success`: `true`.  

**Verification**  
- Confirm `dictionary_attached` is in `available_outputs` before group expansions.  
- Validate the expanded group key is present and publication status is successful.  

**Constraints / Guardrails**  
- **Order Dependency**: `load_dictionary` must precede group expansions to avoid voiding the worksheet.  
- **No Redundancy**: Ensure no prior expansions of `period`, `store`, or `account` exist to prevent duplicate operations.  
- **Prerequisite Check**: Fail if `load_dictionary` is not applied before expansions.  

**Output**  
- The expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
