---
name: dependency-r08-r11
description: |
  Expand Account Using Reusable Group Expansion
---

### Expand Account Using Reusable Group Expansion

**Purpose**  
Perform the expansion of the account group to generate the `account_expanded` output by reusing the generalized `expand-group` skill.

**When to Use**  
- When the required deliverable is `account_expanded`.  
- When the worksheet contains `base_worksheet`, `account_index`, and `dictionary_attached`.  
- When the account group is the outermost remaining group.  

**Inputs / Expected Context**  
- The worksheet must contain `base_worksheet`, `account_index`, and `dictionary_attached`.  
- The account group must be the outermost remaining group in `available_outputs`.  

**Workflow**  
1. **Verify Prerequisites**: Confirm `account_index` and `dictionary_attached` are present in `available_outputs`.  
2. **Expand Group**: [reuse skill: expand-group | when: expand account | provides: expand group] to generate `account_expanded`.  
3. **Validate Output**: Ensure `account_expanded` appears in `available_outputs` after expansion.  
4. **Proceed**: Use `account_expanded` as a prerequisite for subsequent steps (e.g., mapping or aggregation).  

**Verification**  
- Confirm `account_expanded` is present in `available_outputs` after execution.  
- Ensure no irreversible failures occur during expansion (e.g., non-outermost group).  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the account group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes `account_index` and `dictionary_attached` are already in `available_outputs`.  
- **No Redundancy**: This skill only handles account expansion; it does not manage aggregation or mapping.  

**Output**  
- The `account_expanded` output added to `available_outputs` via the generalized `expand-group` operation.
