---
name: expand-group
description: |
  Expand a specific group (store, period, or account) using the corresponding expand tool to produce the group's expanded output.
---

### Skill: Expand Group for Required Output  
**Purpose**  
Provide a reusable operation to expand group hierarchies (store, period, account) using the appropriate `expand_*` tool.  

**When to Use**  
When a deliverable requires expanding a specific group type (store, period, or account) and the worksheet lacks the corresponding expanded output. Confirm via `inspect` that the group is not already expanded.  

**Inputs / Expected Context**  
- A group type parameter (`store`, `period`, or `account`).  
- A confirmed absence of the target expanded output (e.g., `store_expanded`, `period_expanded`, `account_expanded`).  

**Workflow**  
1. Use `inspect` to verify the target group is not already expanded.  
2. Reuse the appropriate `expand_*` tool based on the group type:  
   ```text  
   [reuse skill: expand_store | when: store group | provides: store_expanded]  
   [reuse skill: expand_period | when: period group | provides: period_expanded]  
   [reuse skill: expand_account | when: account group | provides: account_expanded]  
   ```  
3. Apply the selected tool to generate the expanded group output.  

**Verification**  
Check that the worksheet now contains the expanded group output (e.g., `store_expanded`).  

**Constraints / Guardrails**  
- Only valid for group expansion tasks; other operations (e.g., `map_lines`, `aggregate`) are outside scope.  
- Fails if prerequisites for `expand_*` tools are missing (handled by tool constraints).  

**Output**  
The expanded group output (e.g., `store_expanded`, `period_expanded`, `account_expanded`) as required by the deliverable.
