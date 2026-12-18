---
name: dependency-r01-r09
description: |
  Provisional Skill: Account Index Generation via Expand-Group Reuse
---

### Provisional Skill: Account Index Generation via Expand-Group Reuse  
**Supported Rule**: To produce the `account_index` output, **expand the account group** using the `expand-group` skill before using `index_accounts`. Publishing is valid **only after** `account_index` is available.  
**Applicability**: This sequence applies when the target deliverable is `account_index`, and the starting_stock includes `base_worksheet`, `period_expanded`, and `store_expanded` (but not `account_expanded`).  

**Workflow**  
1. **Expand Account Group**:  
   [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]  
   - Trigger `expand-group` with group type `account` to generate `account_expanded`.  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.  
2. **Index Accounts**: Apply `index_accounts` to create `account_index` from `account_expanded`.  
3. **Publish**: Submit `account_index` for delivery once validated.  

**Verification**  
- Confirm `account_expanded` is present in `available_outputs` after expansion.  
- Validate `account_index` meets publication criteria (`task_success: true`).  

**Constraints / Guardrails**  
- **Single Group Expansion**: Only `account_expanded` is expanded here; other groups require separate calls.  
- **Prerequisite Check**: Ensure `base_worksheet` and `period_expanded/store_expanded` are available before expansion.  
- **No Redundancy**: Reapplying `expand-group` on an already expanded group voids the candidate.  

**Output**  
The `account_index` output, generated via `expand-group` → `index_accounts` workflow.
