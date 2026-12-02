---
name: dependency-r11-r13
description: |
  Expand Groups in Outermost Order using shared expansion capability
---

### Expand Groups in Outermost Order

**Purpose**  
Expand a group (account, store, or period) in outermost order by reusing the standardized expand-group-output skill.

**When to Use**  
Use this skill when the deliverable requires expanding a single group (account, store, or period) in outermost order. It delegates to the shared expand-group-output skill for expansion logic.

**Inputs / Expected Context**  
- The target group must be one of: `account_expanded`, `store_expanded`, or `period_expanded`.  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `dictionary_attached` if needed).  
- The target group must be the outermost exposed group in the worksheet hierarchy.  

**Workflow**  
1. **Identify Target Group**: Determine which group (account, store, or period) is required for the deliverable.  
2. **Delegate to Shared Skill**:  
   [reuse skill: expand-group-output | when: group expansion required | provides: expanded group output]  
3. **Verify Output**: Confirm the specified expanded output appears in `available_outputs`.  
4. **Publish Worksheet**: Immediately publish the worksheet to fulfill the deliverable.  

**Verification**  
- Check that the target expanded output (e.g., `account_expanded`) appears in `available_outputs`.  
- Confirm publication succeeds with no missing prerequisites or errors.  

**Constraints / Guardrails**  
- Only supports direct expansion of one group at a time (account, store, or period).  
- The expanded output must be the sole deliverable; additional outputs are not supported.  
- The target group must be the outermost exposed group; otherwise, expansion fails.  

**Output**  
- The expanded group output (`account_expanded`, `store_expanded`, or `period_expanded`) materialized on the worksheet.  
- The worksheet published with the deliverable fulfilled.
