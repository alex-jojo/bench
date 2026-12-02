---
name: expand-group
description: |
  Expand a specific group (period, account, or store) to produce the corresponding expanded output.
---

### Expand Group
**Purpose**  
Perform the expansion of a specific group (period, account, or `store`) to generate the required expanded output (`period_expanded`, `account_expanded`, or `store_expanded`). This skill abstracts the common operation of group expansion while preserving task-specific logic in higher-level skills.

**When to Use**  
- When the required output is a group expansion (`period_expanded`, `account_expanded`, or `store_expanded`).  
- When the worksheet lacks the expanded group output and the group is the outermost remaining group.  

**Inputs / Expected Context**  
- A group type (`period`, `account`, or `store`) to expand.  
- The worksheet must not already contain the expanded group output in `available_outputs`.  
- The group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Identify Group Type**: Determine which group (period, account, or `store`) needs expansion based on the required deliverable.  
2. **Reuse Expand Operation**: [reuse skill: expand-group | when: group type identified | provides: group expansion]  
3. **Expand Group**: Apply the corresponding `expand_*` tool (`expand_period`, `expand_account`, or `expand_store`) to generate the expanded output.  
4. **Verify Availability**: Confirm the expanded group output appears in `available_outputs` after expansion.  
5. **Proceed**: Use the expanded output as a prerequisite for subsequent steps (e.g., mapping, aggregation, or publication).  

**Verification**  
- Check that the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) is present in `available_outputs`.  
- Ensure no irreversible failures occur during expansion (e.g., attempting to expand a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes the group is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only performs the expansion.  

**Output**  
- The expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) added to `available_outputs`.
