---
name: dependency-r08-r03
description: |
  Skill: Direct Expansion for Store Key Materialization using reusable group expansion
---

### Skill: Direct Expansion for Store Key Materialization  
**Purpose**  
Materialize the `store_expanded` deliverable by reusing the generalized group expansion capability from `expand-group` when the target explicitly requires `store_expanded` and no other grouping expansions are needed.  

**When to Use**  
- When the required output is `store_expanded` and no other group expansions (e.g., `account_expanded`, `period_expanded`) are required.  
- When the worksheet lacks the `store_expanded` output and the `store` group is the outermost remaining group.  

**Inputs / Expected Context**  
- The worksheet must not already contain `store_expanded` in `available_outputs`.  
- The `store` group must be the outermost remaining group to avoid voiding the candidate.  
- A clear requirement for the `store_expanded` deliverable.  

**Workflow**  
1. **Verify Group State**: Confirm the `store` group is the outermost remaining group and not already present in `available_outputs`.  
2. **Reuse Group Expansion**:  
   [reuse skill: expand-group | when: store expansion required | provides: store_expanded]  
3. **Verify Availability**: Confirm `store_expanded` appears in `available_outputs` after expansion.  
4. **Proceed**: Use `store_expanded` as a prerequisite for subsequent steps (e.g., publication).  

**Verification**  
- Check that `store_expanded` is present in `available_outputs` after expansion.  
- Ensure no irreversible failures occur during expansion (e.g., attempting to expand a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: The `store` group must be the outermost remaining group; otherwise, expansion voids the candidate.  
- **Prerequisite Check**: This skill assumes `store_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill only handles store-specific expansion; it does not perform aggregation or mapping.  

**Output**  
- The `store_expanded` output added to `available_outputs`, enabling publication when the worksheet meets the deliverable.
