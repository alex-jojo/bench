---
name: dependency-r08-r17
description: |
  Provisional Skill: Dictionary Attachment and Group Expansion Precedes Mapping for Reporting Lines
---

### Provisional Skill: Dictionary Attachment and Group Expansion Precedes Mapping for Reporting Lines

#### **Established Observations**  
1. **Necessity of `load_dictionary`**: The trajectory confirms that attaching the account dictionary (`dictionary_attached`) is a prerequisite for subsequent processing.  
2. **Group Expansion Requirement**: The shared `expand-group` operation must precede `map_lines` to ensure expanded group outputs (`period_expanded`, `account_expanded`, or `store_expanded`) are available.  
3. **Irrelevance of `aggregate`**: The attempt to use `aggregate` failed immediately, voiding the candidate.  

#### **Distinguished Possibilities**  
- **Ruled Out**: The use of `aggregate` is invalid here.  
- **Confirmed**: Invoking `expand-group` (after `load_dictionary`) is required to produce the expanded group output needed for `map_lines`.  

#### **Applicability and Constraints**  
- **Rule**: For tasks requiring `mapped_rows`, `load_dictionary` must precede `expand-group`, which in turn must precede `map_lines`. Aggregation tools like `aggregate` are irrelevant.  
- **Limitation**: This skill applies only to workflows where `mapped_rows` is the target output and `dictionary_attached` is already available.  

#### **Citations**  
- Trajectory **R17** confirms the failure of `aggregate` (Step 4) and the success of `load_dictionary` (Step 2).  

[reuse skill: expand-group | when: group expansion required | provides: expanded group output]

#### **Workflow**  
1. **Attach Dictionary**: Use `load_dictionary` to ensure the account dictionary is attached to the workbook.  
2. **Expand Group**: [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
   - Identify the required group type (period, account, or store) from the context.  
   - Expand the group using the corresponding `expand_*` tool (`expand_period`, `expand_account`, or `expand_store`).  
   - Verify the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) appears in `available_outputs`.  
3. **Map Lines**: Proceed to `map_lines` after confirming the expanded group output is available.  

#### **Verification**  
- Confirm `dictionary_attached` and the expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) are present in `available_outputs`.  
- Ensure no irreversible failures occur during expansion (e.g., attempting to expand a non-outermost group).  

#### **Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding a non-outermost group voids the candidate. Always verify the group is the outermost remaining.  
- **Prerequisite Check**: This skill assumes the group is missing from `available_outputs`. If it is already present, this skill is unnecessary.  
- **No Redundancy**: This skill does not handle aggregation or mapping; it only ensures the expanded group output is available for subsequent steps.  

#### **Output**  
- The expanded group output (`period_expanded`, `account_expanded`, or `store_expanded`) added to `available_outputs`.  
- The `mapped_rows` output produced by `map_lines` after this skill completes.
