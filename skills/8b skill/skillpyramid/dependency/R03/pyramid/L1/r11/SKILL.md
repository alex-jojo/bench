---
name: dependency-r03-r11
description: |
  Expand the account group by reusing the shared expand-group operation with account-specific parameters
---

### Expand Account Dependency on Source Rows

**Purpose**  
Expand the account group by reusing the shared `expand-group` operation with account-specific parameters, ensuring prerequisite data is available.

**When to Use**  
Use this skill when expanding the account group as part of a workflow requiring account-specific expansion logic, delegating the core expansion operation to the shared `expand-group` skill.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and required preconditions (e.g., `dictionary_attached`).  
- `source_rows` (or its replacement `mapped_rows`) must be available to satisfy the `expand_account` tool's prerequisite.  

**Workflow**  
1. [reuse skill: expand-group | when: expand account | provides: expand account]  
   - Trigger the shared `expand-group` operation with group type set to "account".  
2. Verify `account_expanded` is available in `available_outputs` after the expansion tool is applied.  

**Verification**  
Confirm `account_expanded` appears in `available_outputs` and that the operation did not fail due to missing prerequisites.  

**Constraints / Guardrails**  
- This skill is a specialized case of `expand-group` focused on account expansion.  
- Requires `source_rows` (or `mapped_rows`) to be present; missing prerequisites will void the operation.  
- Cannot handle multiple group expansions or workflows requiring additional steps beyond account expansion.  

**Output**  
The `account_expanded` output is available for subsequent steps in the workflow.
