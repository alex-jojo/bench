---
name: dependency-r06-r19
description: |
  Provisional Skill: **Account Index Generation via `index_accounts` is Required Before Publication**
---

### Provisional Skill: **Account Index Generation via `index_accounts` is Required Before Publication**

#### **Supported Rules**  
1. **Mandatory Processing Step**: The `index_accounts` tool must be applied to produce the `account_index` output, which is the target deliverable.  
   - **Applicability**: This rule applies when the work order explicitly requires the `account_index` output.  
   - **Evidence**: Trajectory R19 failed publication without `account_index`, confirming its necessity.  

2. **Order of Operations**: Expansions (e.g., `expand_store`) and inspections are insufficient to satisfy the deliverable.  
   - **Applicability**: This rule applies when the deliverable depends on a specific tool's output (e.g., `account_index`).  
   - **Evidence**: Trajectory R19 expanded `store_expanded` but failed to generate `account_index`.  

3. **Single-Use Processing**: Redundant steps (e.g., re-expanding a group) void the candidate.  
   - **Applicability**: This rule applies when redundant steps are attempted.  
   - **Evidence**: Trajectory R19 included `expand_store` but no steps to resolve missing `account_index`.  

#### **Unresolved Cases**  
- **Alternative Explanations**:  
  - `load_dictionary` might be required for `index_accounts`, but trajectory R19 did not use it.  
  - `map_lines` might be necessary for mapping, but the trajectory’s target deliverable does not explicitly require this.  

#### **Citations**  
- **Trajectory R19**: Absence of `index_accounts` and failed publication confirm `account_index` is a prerequisite.  

#### **Limitations**  
- This skill applies only to work orders requiring the `account_index` output.  

## Workflow
1. [reuse skill: direct-group-expansion | when: account expansion needed | provides: expanded account group]  
2. Apply the `index_accounts` tool to produce the `account_index` output.  
3. Verify `account_index` is available in `available_outputs`.  
4. Publish the worksheet if the deliverable is satisfied by `account_index`.  

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.  
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.  
- **No intermediate steps**: This operation bypasses mapping or aggregation unless explicitly required by the deliverable.
