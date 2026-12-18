---
name: dependency-r01-r13
description: |
  Provisional Skill: Account Expansion Dependency and Failure Conditions
---

### Provisional Skill: Account Expansion Dependency and Failure Conditions

**Supported Rules:**  
1. **Necessity of Account Expansion:** The `expand-group` skill (for account type) is critical for producing the required output `account_expanded`, which is explicitly mandated by the work order.  
2. **Prerequisite Sensitivity:** Attempting account expansion without prior steps (e.g., `load_dictionary`) may result in failure, as the `expand-group` tool's execution depends on unmet prerequisites.  
3. **Irreversible Failure Consequences:** If `expand-group` is applied after being previously executed (by the supplier or during the order), it triggers a `candidate_void` error, terminating the order.  

**Applicability:**  
- This rule applies when the work order requires `account_expanded` and the `expand-group` skill is used for account expansion.  
- It is relevant in scenarios where the `account_index` (starting_stock) is present but `account_expanded` is not yet generated.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure in trajectory R13 may stem from missing the `load_dictionary` step, which is a prerequisite for `expand-group` (as implied by the tool's dependency on the dictionary). However, this is not explicitly confirmed in the trajectory.  
- **Ruled Out:** The failure is not due to `expand-group` being redundantly applied (since `account_expanded` was not in the starting_stock).  

**Alternative Explanations:**  
- The failure could result from an unmet prerequisite (e.g., missing dictionary attachment) or an irreversible conflict (e.g., prior execution of `expand-group`). The trajectory does not resolve this ambiguity.  

**Caveat:**  
A single instance (R13) cannot establish universal rules. The failure may depend on context-specific prerequisites or ordering constraints not captured in this example.

## Workflow
1. **Trigger Account Expansion**: Use [reuse skill: expand-group | when: account expansion | provides: account group expansion] to generate `account_expanded`.  
2. **Verify Prerequisites**: Ensure `load_dictionary` is applied before invoking `expand-group` (as implied by tool dependencies).  
3. **Check Availability**: Confirm `account_expanded` appears in `available_outputs` via `inspect` before proceeding.  
4. **Publish**: If the deliverable requires only `account_expanded`, publish immediately after expansion.  

## Constraints / Guardrails
- **Prerequisite Check**: Ensure `load_dictionary` is applied before invoking `expand-group` for account expansion.  
- **No Redundancy**: Reapplying `expand-group` on an already expanded account group voids the candidate.  
- **Single Group Expansion**: Only account group expansion is supported via this skill; other group types require separate workflows.  

## Output
The `account_expanded` output as a standalone output, contingent on successful prerequisite fulfillment and absence of prior expansion.
