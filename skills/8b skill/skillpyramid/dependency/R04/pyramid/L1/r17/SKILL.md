---
name: dependency-r04-r17
description: |
  Load the dictionary and expand a group to generate `mapped_rows` via reusable operations.
---

### Load Dictionary and Expand Group  
**Purpose**  
Load the account dictionary and expand a required group (store, account, or period) to produce `mapped_rows` through a reusable expansion operation.  

**When to Use**  
- When the target deliverable is `mapped_rows` and a group expansion is required as a prerequisite.  
- When the workflow includes both dictionary loading and group expansion steps.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`).  
- The specific group to expand (`store`, `account`, or `period`).  

**Workflow**  
1. **Load the dictionary** using `[reuse skill: expand-group | when: load_dictionary | provides: dictionary_attached]` to attach the account dictionary.  
2. **Expand the required group** using `[reuse skill: expand-group | when: expand_store | provides: store_expanded]` (or similar for `account_expanded`/`period_expanded`).  
3. **Map lines** to generate `mapped_rows` from the expanded group.  
4. **Publish** the worksheet if the output meets the deliverable criteria.  

**Verification**  
- Confirm `dictionary_attached` and the expanded group output (e.g., `store_expanded`) are present in `available_outputs`.  
- Ensure `mapped_rows` is generated without unnecessary steps like `aggregate`.  

**Constraints / Guardrails**  
- **Single-step requirement**: Group expansion must be atomic and cannot be combined with other steps (e.g., `map_lines`) in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `mapped_rows` output directly satisfies the deliverable, leveraging reusable group expansion via `expand-group`.
