---
name: dependency-r01-r11
description: |
  Provisional Skill: Order of Expansion Operations with Reuse
---

### Provisional Skill: Order of Expansion Operations with Reuse

**Supported Rules:**  
- **Expand_store must be performed after mapping lines (map_lines) and index_accounts to ensure data readiness.**  
- **Attempting to expand_store prematurely (before mapping) invalidates the candidate, as evidenced by trajectory R11's failure.**  

**Applicability:**  
This rule applies when the target deliverable requires `store_expanded`, and the worksheet contains `base_worksheet` with unprocessed source data. It ensures prerequisites like `mapped_rows` and `account_index` are completed before expansion.  

**Unresolved Cases:**  
- **Dependency on other expansions (e.g., `expand_account` or `expand_period`)**: The trajectory does not test whether these must precede `expand_store`.  
- **Alternative prerequisites**: Untested if `dictionary_attached` or `aggregate` operations influence expansion validity.  

**Observations:**  
- Trajectory R11 failed at Step 4 when `expand_store` was attempted before `map_lines`, resulting in a voided candidate.  
- `index_accounts` and `load_dictionary` were completed, but insufficient for expansion alone.  

**Caveats:**  
A single failure does not confirm a universal rule. Further testing is required to determine if `expand_store` depends on other operations or if it can be interleaved with mapping.

## Workflow
1. **Verify Prerequisites**: Confirm `mapped_rows` and `account_index` are complete in `available_outputs`.  
2. **Delegate Expansion**: [reuse skill: expand-group-publish | when: store expansion required | provides: store_expanded]  
3. **Validate Outcome**: Check `store_expanded` appears in `available_outputs` and publication succeeds with `task_success: true`.

## Constraints / Guardrails
- **Prerequisite Check**: Must use `expand-group-publish` only after `map_lines` and `index_accounts`.  
- **No Redundancy**: Avoid calling `expand_store` directly; use the reusable skill instead.  
- **Group Specificity**: Only applies to `store_expanded` operations; other groups require different handling.

## Output
- The worksheet contains `store_expanded` from `expand-group-publish`.  
- Publication status shows `publication_accepted: true` and `task_success: true`.
