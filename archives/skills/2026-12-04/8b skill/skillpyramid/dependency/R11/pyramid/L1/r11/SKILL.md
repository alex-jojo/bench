---
name: dependency-r11-r11
description: |
  Enforce expansion order dependencies between group types
---

### Enforce Expansion Order Dependencies

**Purpose**  
Ensure prerequisite group expansions (account or period) are completed before attempting to expand a store group, preventing irreversible failures.

**When to Use**  
Use this skill when the workflow includes expanding a store group (`store_expanded`) and requires validation of prerequisite group expansions (account or period).

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs.  
- The target output must be `store_expanded`, requiring prior completion of `account_expanded` or `period_expanded`.  
- The `expand-group-output` skill must be available for delegating group expansion operations.  

**Workflow**  
1. **Check Target Group**: Identify if the deliverable requires `store_expanded`.  
2. **Reuse Expansion Skill**:  
   [reuse skill: expand-group-output | when: store_expanded | provides: store_expanded]  
   - This delegates to `expand-group-output` to handle the store expansion.  
3. **Validate Prerequisites**:  
   - Confirm `account_expanded` or `period_expanded` exists in `available_outputs` before proceeding.  
   - If missing, trigger an error to prevent irreversible failure.  
4. **Proceed with Expansion**: Allow `expand-group-output` to execute `expand_store` after prerequisites are met.  

**Verification**  
- Ensure `store_expanded` appears in `available_outputs` only after `account_expanded` or `period_expanded` is present.  
- Confirm no irreversible failures occur during expansion.  

**Constraints / Guardrails**  
- Only applies to workflows targeting `store_expanded`.  
- Requires `expand-group-output` to be available for delegation.  
- Does not handle non-store group expansions or alternative prerequisites (e.g., `dictionary_attached`).  

**Output**  
- The worksheet with `store_expanded` materialized after validating prerequisite expansions.  
- No irreversible failures due to missing prerequisites.
