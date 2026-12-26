---
name: dependency-r08-r04
description: |
  Attach dictionary after ensuring required group expansions via reuse of expand-group
---

### Provisional Skill: Dictionary Attachment with Group Expansion Prerequisite  
**Purpose**  
Attach the account dictionary to the worksheet, relying on `expand-group` to handle group expansions as prerequisites.  

**When to Use**  
- When the required output is `dictionary_attached` and it is not present in `available_outputs`.  
- When group expansions (`period_expanded`, `account_expanded`, or `store_expanded`) are prerequisites for dictionary attachment.  

**Inputs / Expected Context**  
- The worksheet must lack `dictionary_attached` in `available_outputs`.  
- The outermost group (period, account, or store) must be expandable to enable subsequent dictionary operations.  

**Workflow**  
1. **Check Group Expansion**:  
   - Verify if `period_expanded`, `account_expanded`, or `store_expanded` exists in `available_outputs`.  
   - If missing, invoke:  
     [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
2. **Attach Dictionary**:  
   - Use `load_dictionary` to produce `dictionary_attached` if it is still missing.  
3. **Proceed**:  
   - Use `dictionary_attached` as a prerequisite for subsequent steps (e.g., mapping, aggregation, or publication).  

**Verification**  
- Check that `dictionary_attached` is present in `available_outputs`.  
- Ensure no irreversible failures occur during group expansion or dictionary attachment.  

**Constraints / Guardrails**  
- **Group Expansion Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes the group is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only ensures group expansion and dictionary attachment via `expand-group`.  

**Output**  
- The `dictionary_attached` output added to `available_outputs` after completing group expansion and dictionary attachment.
