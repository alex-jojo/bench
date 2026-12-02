---
name: dependency-r08-r12
description: |
  Skill: Dictionary Attachment Precedence
---

### Skill: Dictionary Attachment Precedence  
**Purpose**  
Ensure the account dictionary is loaded before any group expansions to prevent candidate voidance.  

**When to Use**  
- When the target requires `dictionary_attached` and subsequent group expansions (`expand_period`, `expand_account`, or `expand_store`).  
- When the worksheet lacks the dictionary attachment and expansions are needed.  

**Inputs / Expected Context**  
- The worksheet must not already contain `dictionary_attached` in `available_outputs`.  
- The group to expand (period, account, or store) must be the outermost remaining group.  

**Workflow**  
1. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary to the workbook.  
2. **Reuse Expand Group**: [reuse skill: expand-group | when: dictionary is loaded | provides: group expansion]  
3. **Verify Availability**: Confirm `dictionary_attached` and the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) appear in `available_outputs`.  

**Verification**  
- Check `dictionary_attached` is present in `available_outputs` after step 1.  
- Ensure the expanded group output is present after step 2.  
- Confirm no irreversible failures occurred due to missing prerequisites or incorrect sequencing.  

**Constraints / Guardrails**  
- **Dictionary Prerequisite**: This skill assumes the dictionary is available in `starting_stock`. If missing, the tool may fail regardless of order.  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only ensures correct sequencing of dictionary loading and group expansion.  

**Output**  
- The dictionary attachment (`dictionary_attached`) and the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) added to `available_outputs`.
