---
name: dependency-r03-r02
description: |
  Provisional Skill: **Group Expansion Sequence for Account Materialization with Reuse**
---

### Provisional Skill: **Group Expansion Sequence for Account Materialization with Reuse**

**Supported Rule:**  
To achieve the required output `account_expanded` for the "Account handoff" task, expand the `store` group **before** expanding the `account` group using the `expand-group` skill. This sequence ensures the worksheet meets the deliverable criteria for publication.

**Applicability:**  
This rule applies when the task requires `account_expanded` as the final output, and the initial worksheet contains `base_worksheet` and `dictionary_attached` but lacks `store_expanded` and `account_expanded`. It assumes the need to open outermost groups sequentially, as per tool descriptions.

**Unresolved Cases:**  
- **Alternative Order:** Expanding `account` first might also work if `store_expanded` is not a prerequisite for `account_expanded`. This remains untested.  
- **Dependency Ambiguity:** The tool descriptions do not explicitly state dependencies between `expand_store` and `expand_account`, leaving room for alternative valid sequences.  

**Observations from Trajectory R02:**  
- Expanding `store` (via `expand-group`) and `account` (via `expand-group`) produced `store_expanded` and `account_expanded`, respectively.  
- Publishing after these steps was accepted, confirming the sequence as valid.  
- The evidence rules out the possibility of achieving `account_expanded` without first expanding `store` in this context, though this may not generalize.  

**Caveats:**  
- A single trajectory cannot confirm this is the only valid sequence.  
- If `store_expanded` were already present, expanding `account` directly might suffice.  

**Citation:**  
Trajectory ID: `R02` (synthetic, actual_configurable_CPU_backend_reference_execution).

**Workflow**  
1. [reuse skill: expand-group | when: expand store | provides: store_expanded]  
2. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
3. Verify `store_expanded` and `account_expanded` are available in `available_outputs`.  
4. Publish when the worksheet meets the requested deliverable.  

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and `dictionary_attached`.  
- The group to expand must be specified (store, account, or period).  

**Verification**  
Check that `store_expanded` and `account_expanded` are present in `available_outputs` after the expansion steps.  

**Constraints / Guardrails**  
- This skill is narrow and cannot handle workflows requiring additional steps (e.g., mapping, indexing).  
- The `expand-group` skill must be applied directly for each group; reordering or combining with other tools is outside the scope.  

**Output**  
The expanded group outputs `store_expanded` and `account_expanded` are available for subsequent steps.
