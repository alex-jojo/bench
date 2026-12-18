---
name: dependency-r09-r18
description: |
  Ensure `account_expanded` output via shared `expand-group` operation
---

### Provisional Skill: **Necessity of `expand-group` for `account_expanded` Output**

**Supported Rule**:  
The `account_expanded` output requires explicitly invoking the shared `expand-group` operation with the `account` group parameter. This is critical for materializing source account codes, as demonstrated by trajectory failures when this step was omitted.

**Applicability**:  
This rule applies to work orders needing `account_expanded` as a deliverable. It ensures the atomic `expand-group` operation is invoked with the `account` parameter when account-level expansion is required.

**Workflow**
1. [reuse skill: expand-group | when: account group required | provides: account_expanded]

**Constraints / Guardrails**
- The `account` group must be the outermost remaining group.
- This operation is single-use and voids the candidate if reapplied.

**Verification**
Confirm `account_expanded` appears in `available_outputs` after the reuse operation.

**Inputs / Expected Context**
The worksheet must contain the base supplier batch and have the `account` group as the outermost remaining group.

**Output**
The `account_expanded` output as required by the deliverable.
