---
name: dependency-r04-r19
description: |
  Ensure dictionary is loaded before publishing, with optional group expansion via reusable `expand-group` operation.
---

### Ensure Dictionary and Group Expansion
**Purpose**  
Load the account dictionary and expand a required group (store, account, or period) before publishing to meet deliverable requirements.

**When to Use**  
- When the target output explicitly requires `dictionary_attached` (e.g., "dictionary handoff" work orders).  
- When group expansion (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is a prerequisite for publication.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`).  
- The specific group to expand (`store`, `account`, or `period`) if required.  

**Workflow**  
1. **[reuse skill: expand-group | when: group expansion needed | provides: expanded group output]**  
   - Apply the `expand_*` tool (e.g., `expand_store`, `expand_account`, or `expand_period`) to the specified group.  
   - Verify the output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available in `available_outputs`.  
2. **Load the dictionary** using `load_dictionary` to produce `dictionary_attached`.  
3. **Publish** the worksheet immediately if all prerequisites (dictionary and group expansion) are met.  

**Verification**  
- Confirm `dictionary_attached` and the expanded group output (e.g., `store_expanded`) are present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Prerequisite dependency**: Group expansion and dictionary loading must succeed for publication to proceed.  
- **Irreversible failure**: Missing either prerequisite voids the candidate.  
- **Optional expansion**: Group expansion is only required if the deliverable explicitly depends on expanded group outputs.  

**Output**  
- The `dictionary_attached` output and expanded group output (if applicable) directly satisfy the deliverable.
