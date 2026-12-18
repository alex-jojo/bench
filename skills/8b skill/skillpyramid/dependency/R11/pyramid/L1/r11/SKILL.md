---
name: dependency-r11-r11
description: |
  Store expansion dependency using direct-group-expansion
---

### Provisional Skill: Store Expansion Dependency  
**Supported Rule**: The `direct-group-expansion` skill is used to expand the store group when `store_expanded` is required, avoiding redundant operations and prerequisite failures.  
**Applicability**: When the target output is `store_expanded` and the worksheet contains `base_worksheet` but lacks `store_expanded` or its dependencies.  
**Observations**:  
- Reusing `direct-group-expansion` for store expansion ensures proper sequencing and avoids candidate_void failures from redundant operations.  
- The shared skill handles prerequisite validation (e.g., `dictionary_attached`, `index_accounts`) and group expansion logic.  

**Cited Trajectory**: R11 (step 4, `expand_store` failure resolved via reuse).  

[reuse skill: direct-group-expansion | when: store expansion needed | provides: store_expanded]

## Workflow
1. **Check Worksheet State**: Confirm `base_worksheet` is present and `store_expanded` is missing.  
2. **Expand Store Group**: Delegate to `direct-group-expansion` to perform `expand_store` with proper prerequisite validation.  
3. **Verify Output**: Ensure `store_expanded` is generated and no redundant operations occurred.  
4. **Publish**: If `store_expanded` matches the deliverable, finalize the task.  

## Verification
- Confirm `store_expanded` exists in the worksheet after expansion.  
- Ensure no failed operations or redundant tool applications occurred.  

## Constraints / Guardrails
- **Dependent on Shared Skill**: Requires `direct-group-expansion` to handle expansion logic and prerequisites.  
- **Single Group Focus**: Only applicable for store expansion; other group types use separate workflows.  
- **No Redundant Steps**: Assumes `direct-group-expansion` handles failure prevention and sequencing.
