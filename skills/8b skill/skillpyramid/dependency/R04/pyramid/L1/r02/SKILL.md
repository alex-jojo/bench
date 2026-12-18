---
name: dependency-r04-r02
description: |
  Expand account group using the shared `expand-group` operation when account expansion is required.
---

### Provisional Skill: **Account Expansion via Reusable Group Expansion**

**Purpose**  
Expand the account group using the shared `expand-group` operation to produce `account_expanded`, enabling direct publication when the deliverable requires only this output.

**When to Use**  
- When the target output is explicitly `account_expanded` and no other group expansions (e.g., `store_expanded`, `period_expanded`) are needed.  
- When the worksheet meets the deliverable criteria immediately after expanding the account group.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`).  
- The requirement for `account_expanded` as the sole deliverable output.  

**Workflow**  
1. [reuse skill: expand-group | when: account expansion required | provides: account_expanded]  
2. Verify `account_expanded` is available in `available_outputs`.  
3. Publish the worksheet if the deliverable criteria are met.  

**Verification**  
- Confirm `account_expanded` is present in `available_outputs` after step 1.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps (e.g., `map_lines`) in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The expanded account output (`account_expanded`) directly satisfies the deliverable.
