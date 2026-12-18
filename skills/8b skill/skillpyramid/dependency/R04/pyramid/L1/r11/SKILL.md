---
name: dependency-r04-r11
description: |
  Validate prerequisites for expanding an account group using the shared expand-group skill
---

### Prerequisite Validation for Account Expansion

**Purpose**  
Ensure the worksheet meets prerequisites for expanding an account group by delegating to the shared `expand-group` skill.

**When to Use**  
- When validating prerequisites for `expand_account` before applying the operation.  
- When the target output is `account_expanded` and no additional processing is required.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`, `dictionary_attached`).  
- The specific group to expand (`account`).  

**Workflow**  
1. **Reuse the `expand-group` skill** with the `account` group to validate prerequisites.  
   ```text
   [reuse skill: expand-group | when: account | provides: account_expanded]
   ```  
2. **Verify the output** (`account_expanded`) is available in `available_outputs`.  
3. **Publish** the worksheet if the output meets the deliverable criteria.  

**Verification**  
- Confirm the `account_expanded` output is present in `available_outputs`.  
- Ensure no additional steps (e.g., `map_lines`, `aggregate`) are required for the deliverable.  

**Constraints / Guardrails**  
- **Single-step requirement**: This operation is atomic and cannot be combined with other steps in the same workflow.  
- **Prerequisite dependency**: The group must be expandable in isolation; nested expansions or additional prerequisites (e.g., `dictionary_attached`) are not required for this operation.  
- **Irreversible failure**: Applying this tool to an unexpandable group or missing prerequisites voids the candidate.  

**Output**  
- The `account_expanded` output directly satisfies the deliverable, validated through the shared `expand-group` skill.
