---
name: dependency-r04-r18
description: |
  Provisional Skill: Period Expansion Requirement
---

### Provisional Skill: Period Expansion Requirement

**Supported Rule:**  
If the work order requires `period_expanded` as a deliverable (e.g., for "period key materialization"), the `expand_period` tool **must be applied** before publication. This step is **not optional** and **cannot be inferred** from other expansions (e.g., `expand_store` or `expand_account`).

**Applicability:**  
- When the target explicitly mentions materializing period keys (e.g., "Period handoff").  
- When `period_expanded` is listed as a `required_output` but is missing from `available_outputs` during inspection.  

**Observations from Trajectory R18:**  
- The agent expanded `store` and `account` but **omitted** `expand_period`, leaving `period_expanded` unproduced.  
- The failed publication confirmed that `period_expanded` was **not available** in `available_outputs` at the time of submission.  
- The evidence **rules out** the possibility that `expand_store` or `expand_account` alone would satisfy the deliverable.  

**Untested Possibility:**  
- Whether `expand_period` would succeed if applied **before** `expand_store` or `expand_account` (reordering might affect group expansion dependencies).  

**Alternative Explanations Preserved:**  
- The agent might have misinterpreted the "period key materialization" target as requiring only `store_expanded` or `account_expanded`.  
- The `expand_period` tool might have been deemed unnecessary if the worksheet already contained implicit period data (though this is not supported by the evidence).  

**Actionable Insight:**  
Always inspect `available_outputs` to confirm `period_expanded` is present **before** publishing. If missing, apply `expand_period` explicitly, even if other expansions are completed.
