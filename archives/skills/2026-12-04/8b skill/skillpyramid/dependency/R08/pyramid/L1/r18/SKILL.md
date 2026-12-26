---
name: dependency-r08-r18
description: |
  Expand Store Group Using Reusable Operation
---

### Expand Store Group Using Reusable Operation

**Purpose**  
Expand the store group to produce the `store_expanded` output by reusing the generalized `expand-group` skill.

**When to Use**  
- When the required output is `store_expanded`.  
- When the worksheet lacks `store_expanded` and the store group is the outermost remaining group.  

**Inputs / Expected Context**  
- The worksheet must not already contain `store_expanded` in `available_outputs`.  
- The store group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Check Requirements**: Verify the deliverable requires `store_expanded` and the store group is the outermost remaining.  
2. **Reuse Expand-Group**: [reuse skill: expand-group | when: store group | provides: store expansion]  
3. **Verify Availability**: Confirm `store_expanded` appears in `available_outputs` after expansion.  
4. **Proceed**: Use `store_expanded` as a prerequisite for subsequent steps (e.g., mapping, aggregation, or publication).  

**Verification**  
- Ensure `store_expanded` is present in `available_outputs` after expansion.  
- Confirm no irreversible failures occurred during expansion.  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the store group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `store_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  

**Output**  
- The `store_expanded` output added to `available_outputs`.
