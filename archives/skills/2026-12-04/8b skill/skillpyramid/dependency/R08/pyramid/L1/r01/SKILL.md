---
name: dependency-r08-r01
description: |
  Provisional Skill: Period Expansion via Shared Group Operation
---

### Provisional Skill: Period Expansion via Shared Group Operation  
**Purpose**  
Delegate period expansion to the shared `expand-group` skill, ensuring consistent group expansion logic while preserving task-specific focus on period deliverables.  

**When to Use**  
- When the required output is `period_expanded` and no other grouping expansions are needed.  
- When the worksheet lacks `period_expanded` and the period group is the outermost remaining group.  

**Inputs / Expected Context**  
- The group type is explicitly `period` (implied by this skill's scope).  
- The worksheet must not already contain `period_expanded` in `available_outputs`.  
- The period group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Reuse Shared Expansion**: [reuse skill: expand-group | when: period expansion needed | provides: period_expanded]  
2. **Verify Availability**: Confirm `period_expanded` appears in `available_outputs` after expansion.  
3. **Proceed**: Use `period_expanded` as a prerequisite for subsequent steps (e.g., publication).  

**Verification**  
- Check that `period_expanded` is present in `available_outputs` after expansion.  
- Ensure no irreversible failures occur during expansion (e.g., expanding a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Must verify the period group is the outermost remaining before expansion.  
- **Prerequisite Check**: Assumes `period_expanded` is missing from `available_outputs`.  
- **No Redundancy**: This skill only handles period-specific expansion; does not manage aggregation or mapping.  

**Output**  
- The `period_expanded` output added to `available_outputs`, enabling publication when the worksheet meets the deliverable.
