---
name: dependency-r08-r19
description: |
  Provisional Skill: Dictionary Attachment Precedes Publication with Group Expansion
---

### Provisional Skill: Dictionary Attachment Precedes Publication with Group Expansion

**Purpose**  
Ensure the worksheet includes the required account dictionary before publication, while reusing a standardized group expansion operation.

**When to Use**  
- When the target deliverable requires a dictionary attachment (`dictionary_attached`) and group expansion (`period_expanded`, `account_expanded`, or `store_expanded`).  
- When the worksheet lacks the expanded group output and the group is the outermost remaining group.  

**Inputs / Expected Context**  
- A group type (`period`, `account`, or `store`) to expand.  
- The worksheet must not already contain the expanded group output in `available_outputs`.  
- The group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Expand Group**: [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
   - Apply the `expand_*` tool for the specified group type to generate the expanded output.  
2. **Verify Availability**: Confirm the expanded group output appears in `available_outputs`.  
3. **Attach Dictionary**: Call `load_dictionary` to attach the required account dictionary.  
4. **Proceed**: Use the expanded group and attached dictionary as prerequisites for subsequent steps (e.g., mapping, aggregation, or publication).  

**Verification**  
- Check that the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) is present in `available_outputs`.  
- Confirm `dictionary_attached` is present after `load_dictionary` is called.  
- Ensure no irreversible failures occur during expansion or dictionary attachment.  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes the group is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only performs the expansion and dictionary attachment.  

**Output**  
- The expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) added to `available_outputs`.  
- The `dictionary_attached` output added to `available_outputs` after `load_dictionary` is called.
