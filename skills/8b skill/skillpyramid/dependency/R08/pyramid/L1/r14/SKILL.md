---
name: dependency-r08-r14
description: |
  Avoid Redundant Indexing with Group Expansion
---

### Provisional Skill: Avoid Redundant Indexing  
**Purpose**  
Prevent unnecessary calls to `index_accounts` by reusing the `expand-group` skill to ensure prerequisite group expansion before indexing.

**When to Use**  
- When `account_index` is already present in `available_outputs` (e.g., from `starting_stock`).  
- When the worksheet lacks the expanded account group output (`account_expanded`) and requires it as a prerequisite for indexing.  

**Inputs / Expected Context**  
- A group type (`account`) to expand.  
- The worksheet must not already contain `account_expanded` in `available_outputs`.  
- The `account` group must be the outermost remaining group to avoid voiding the candidate.  

**Workflow**  
1. **Check for Existing Index**: Verify if `account_index` is explicitly listed in `starting_stock` or previously generated.  
2. **Reuse Group Expansion**: [reuse skill: expand-group | when: account group needs expansion | provides: account_expanded]  
3. **Proceed**: Use `account_expanded` as a prerequisite for subsequent steps (e.g., `map_lines`, `aggregate`).  

**Verification**  
- Confirm `account_expanded` appears in `available_outputs` after expansion.  
- Ensure no irreversible failures occur during expansion (e.g., expanding a non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `account_expanded` is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle indexing; it only ensures prerequisite expansion.  

**Output**  
- The expanded account output (`account_expanded`) added to `available_outputs`.
