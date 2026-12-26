---
name: dependency-r01-r14
description: |
  Avoid redundant `index_accounts` when `account_index` exists and reuse `expand-group-publish` for account expansion
---

### Provisional Skill: Avoid Redundant `index_accounts` When `account_index` Exists and Reuse `expand-group-publish`

**Purpose**  
Prevent redundant `index_accounts` operations when `account_index` is already available, while reusing the `expand-group-publish` skill for account group expansion and publication.

**When to Use**  
Use this skill when the deliverable requires checking for existing `account_index` and conditionally expanding the account group via `expand-group-publish` to avoid redundant processing.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand must be explicitly specified (e.g., `account`).  
- `available_outputs` must be inspected to check for `account_index` presence.  

**Workflow**  
1. **Inspect `available_outputs`**: Check if `account_index` exists.  
2. **Conditional Expansion**:  
   - If `account_index` is present, skip `index_accounts` and reuse `expand-group-publish` for account expansion.  
   - If `account_index` is absent, proceed with `index_accounts` as needed.  
3. **Reuse `expand-group-publish`**:  
   - When expanding the `account` group, invoke `[reuse skill: expand-group-publish | when: account group | provides: expand account and publish]` to handle the expansion and immediate publication.  

**Verification**  
- Confirm `account_index` is skipped when present in `available_outputs`.  
- Validate that `expand-group-publish` expands `account_expanded` and publishes the worksheet.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `account` groups are supported for reuse of `expand-group-publish`.  
- **No Redundancy**: Ensure `expand-group-publish` is used only when `account_expanded` is the sole required output.  
- **Prerequisite Check**: Verify `account_index` presence before skipping `index_accounts` to avoid missing prerequisites.  

**Output**  
- The `account_expanded` group key is available in `available_outputs` if expansion is performed.  
- The worksheet is published via `expand-group-publish`, fulfilling the deliverable.
