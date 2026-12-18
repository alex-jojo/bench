---
name: expand-group
description: |
  Expand a specific group (store, account, or period) using the appropriate tool to generate the required output.
---

### Expand Group
**Purpose**  
Expand a specific group (store, account, or period) using the appropriate tool to generate the required output (store_expanded, account_expanded, or period_expanded).

**When to Use**  
Use this skill when you need to expand a single group as a foundational step in a workflow. It is applicable when the required output is a direct expansion of a group and no additional processing (e.g., mapping, indexing) is needed.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand must be specified (store, account, or period).  

**Workflow**  
1. Identify the target group to expand (store, account, or period).  
2. Apply the corresponding expansion tool (`expand_store`, `expand_account`, or `expand_period`).  
3. Verify the output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available in `available_outputs`.  

**Verification**  
Check that the output (e.g., `store_expanded`) is present in `available_outputs` after the expansion tool is applied.  

**Constraints / Guardrails**  
- This skill is narrow and cannot handle multiple group expansions or workflows requiring additional steps (e.g., mapping, indexing).  
- The expansion tool must be applied directly; reordering or combining with other tools (e.g., `map_lines`, `index_accounts`) is outside the scope of this atomic operation.  

**Output**  
The expanded group output (e.g., `store_expanded`, `account_expanded`, or `period_expanded`) is available for subsequent steps.

[reuse skill: expand-group | when: group expansion required | provides: group expansion via tool]
