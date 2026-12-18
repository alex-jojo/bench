---
name: dependency-r04-r16
description: |
  Provisional Skill: **Prerequisite Dependency for Mapping with Group Expansion**
---

### Provisional Skill: **Prerequisite Dependency for Mapping with Group Expansion**

**Purpose**  
Ensure the account dictionary is attached before invoking `map_lines`, and optionally expand a group using the shared `expand-group` operation.

**When to Use**  
- When `map_lines` is used to assign reporting lines, and the account dictionary is not already attached.  
- When the deliverable requires expanding a group (store, account, or period) via the shared `expand-group` operation.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`).  
- The specific group to expand (`store`, `account`, or `period`) if required.  

**Workflow**  
1. **[reuse skill: expand-group | when: group expansion required | provides: expanded group output]**  
   - Apply the `expand-group` skill to the specified group, which internally uses `expand_store`, `expand_account`, or `expand_period` as needed.  
   - Verify the output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available in `available_outputs`.  

2. **Attach the account dictionary** using `load_dictionary` if not already attached.  
   - This ensures `map_lines` has the required `dictionary_attached` prerequisite.  

3. **Invoke `map_lines`** to assign reporting lines to original postings.  
   - If the dictionary is already attached (e.g., from prior steps or supplier-supplied data), skip step 2.  

**Verification**  
- Confirm the expanded group output (if applicable) is present in `available_outputs`.  
- Ensure `dictionary_attached` is available before invoking `map_lines`.  
- Validate that `map_lines` completes without voiding the candidate.  

**Constraints / Guardrails**  
- **Group expansion prerequisite**: If a group expansion is required, it must be performed via `expand-group` before `map_lines`.  
- **Irreversible failure**: Missing `dictionary_attached` or unexpandable groups void the candidate.  
- **Single-step dependency**: This skill cannot be combined with unrelated operations (e.g., `aggregate`) in the same workflow.  

**Output**  
- The expanded group output (if applicable) and the mapped rows (`mapped_rows`) from `map_lines`, ensuring readiness for subsequent steps.
