---
name: dependency-r10-r03
description: |
  Account expansion workflow using reusable group expansion capability
---

### Provisional Skill: **Account Expansion with Atomic Reuse**

**Supported Rule**  
When the required output is `account_expanded`, invoke the atomic group expansion and publication capability. This is confirmed by the trajectory (R03), where `expand_account` (Step 3) generates `account_expanded` in the available outputs, enabling successful publication.  

**Applicability**  
This rule applies when the target deliverable explicitly requires `account_expanded` and no other outputs (e.g., `mapped_rows`, `store_totals`) are needed. It assumes the base worksheet and prerequisites (e.g., `source_rows`) are already present.  

**Workflow**  
1. [reuse skill: expand-group-and-publish | when: required output is account_expanded | provides: group expansion and publication]  
2. Verify `account_expanded` appears in `available_outputs` before finalizing.  

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- Explicit requirement for `account_expanded` as the sole deliverable  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Verification**  
Confirm the expanded group (`account_expanded`) is in `available_outputs` before publishing. Publication succeeds only if the expanded output is valid and no prerequisites are missing for the deliverable.

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding the account group. Other group types must use separate skills.  
- **No Intermediate Steps**: Cannot be applied to workflows requiring mapping, aggregation, or multiple expansions.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `account_expanded` output and a finalized worksheet ready for submission.
