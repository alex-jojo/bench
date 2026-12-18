---
name: dependency-r03-r01
description: |
  Expand the store group using a shared group expansion operation to produce the required `store_expanded` output.
---

### Provisional Skill: Store Expansion via Shared Group Operation  
**Purpose**  
Expand the store group using a shared group expansion operation to produce the required `store_expanded` output.  

**When to Use**  
Use this skill when the work order explicitly requires `store_expanded` and no other grouping operations are needed. It delegates to a shared group expansion capability for consistency.  

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet with no pre-expanded groups.  
- No prior operations like `load_dictionary` are required for this specific case.  

**Workflow**  
1. Confirm the target output is `store_expanded` and the worksheet is unexpanded.  
2. [reuse skill: expand-group | when: expand store group | provides: store_expanded]  
3. Verify `store_expanded` is available in `available_outputs` and publish the result.  

**Verification**  
Check that `store_expanded` appears in `available_outputs` after the shared group expansion operation completes.  

**Constraints / Guardrails**  
- This skill is context-specific to the `store_expanded` output and cannot generalize to other group types.  
- The shared group expansion operation (`expand-group`) must be applied directly; additional tools like `map_lines` or `index_accounts` are outside this scope.  

**Output**  
The `store_expanded` output is available for publication, fulfilling the deliverable requirement.
