---
name: dependency-r01-r03
description: |
  Materialize account group details via reusable group expansion.
---

### Provisional Skill:  
**Rule**: When the target output is `account_expanded` and the deliverable involves materializing original source account codes, delegate to the `expand-group` skill with `account` as the group type.  
**Applicability**: This rule applies when the worksheet lacks `account_expanded` and the task requires exposing account group details without dependencies on other expansions (e.g., `period_expanded` or `store_expanded`).  
**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` or `map_lines` indirectly enable `account_expanded` in alternative workflows?  
- **Evidence Rules Out**: No tool other than `expand_account` produces `account_expanded` (per tool descriptions), and the trajectory confirms `expand_account` suffices here.  

## Purpose
Materialize account group details via the reusable `expand-group` skill.

## When to Use
When the deliverable requires exposing `account_expanded` without dependencies on other group expansions.

## Inputs / Expected Context
- Group type: `account` (explicitly specified in this skill)
- `available_outputs` must not include `account_expanded`

## Workflow
1. **Invoke Expand-Group**: [reuse skill: expand-group | when: group=account | provides: account_expanded]  
2. **Verify Availability**: Confirm `account_expanded` appears in `available_outputs` via `inspect`  
3. **Publish**: If the deliverable requires only `account_expanded`, publish immediately after expansion

## Verification
Check that `account_expanded` is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group can be expanded per call (this skill exclusively handles `account`)  
- **Prerequisite Check**: Ensure the base worksheet contains required inputs (e.g., `base_worksheet`, `account_index`) before expansion  
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate  

## Output
The `account_expanded` group as a standalone output, generated via the `expand-group` skill
