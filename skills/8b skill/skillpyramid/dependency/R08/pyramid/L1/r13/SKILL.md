---
name: dependency-r08-r13
description: |
  Manage group expansion order and prerequisites by delegating to expand-group
---

### Provisional Skill: Group Expansion Order and Prerequisites  
**Purpose**  
Manage group expansion order and prerequisites by delegating group expansion operations to the reusable `expand-group` skill while maintaining workflow constraints.

**When to Use**  
- When managing nested group expansions with outermost group requirements.  
- When ensuring prerequisites like dictionary attachment are met before expansion.  

**Inputs / Expected Context**  
- A group type (`period`, `account`, or `store`) to expand.  
- The worksheet must not already contain the expanded group output in `available_outputs`.  
- The group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Identify Group Type**: Determine which group (period, account, or store) needs expansion based on the required deliverable.  
2. **Reuse Expand-Group**: [reuse skill: expand-group | when: expand period/account/store | provides: group expansion]  
3. **Verify Availability**: Confirm the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) appears in `available_outputs`.  
4. **Proceed**: Use the expanded output as a prerequisite for subsequent steps (e.g., mapping, aggregation, or publication).  

**Verification**  
- Check that the expanded group output is present in `available_outputs`.  
- Ensure no irreversible failures occur during expansion (e.g., attempting to expand a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes the group is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only manages expansion order and prerequisites.  

**Output**  
- The expanded group output added to `available_outputs` via the `expand-group` skill.
