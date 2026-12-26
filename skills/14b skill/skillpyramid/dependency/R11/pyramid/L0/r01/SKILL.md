---
name: dependency-r11-r01
description: |
  Provisional Skill: Account Expansion for Handoff
---

### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required output is `account_expanded` (as in *R01*), the correct action is to call `expand_account` immediately after inspection to materialize source account codes. This satisfies the deliverable and enables successful publication.

**Applicability**:  
- **Observations**: In *R01*, `expand_account` produced `account_expanded` (confirmed via `available_outputs` post-step 2), which directly fulfilled the work order's target.  
- **Resource Efficiency**: The trajectory used 4 calls (inspect → expand_account → inspect → publish), but the minimum required was 2, suggesting redundant inspections may not be necessary.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No need to call `expand_period`, `expand_store`, or `index_accounts` in this case, as `account_expanded` was the sole required output.  
- **Untested Alternatives**: Other paths (e.g., `load_dictionary` first, or reordering operations) were not explored here but remain valid in other contexts.  

**Reservations**:  
A single trajectory cannot confirm that `expand_account` is universally sufficient for `account_expanded`—edge cases may require additional steps (e.g., dictionary resolution). Always verify prerequisites via `inspect` before applying expansions.  

**Cited Evidence**:  
- *R01*: `expand_account` → `account_expanded` (step 2).  
- Terminal success after publication (step 4).
