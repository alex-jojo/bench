---
name: dependency-r01-r18
description: |
  Provisional Skill: **Account Expansion Requirement for Handoff**
---

### Provisional Skill: **Account Expansion Requirement for Handoff**

**Supported Rule:**  
To satisfy the "account_expanded" requirement in the target deliverable, the `expand_account` tool must be executed **before** publication. This is inferred from the trajectory where omitting `expand_account` resulted in a publication rejection due to missing outputs.

**Applicability:**  
This rule applies when the required output explicitly includes `account_expanded` and the starting stock does not already contain it. The trajectory demonstrates that `expand_account` is the sole tool producing this output, making it a necessary step.

**Unresolved Cases:**  
- **Alternative Path:** If `account_expanded` could be derived indirectly (e.g., via aggregation or mapping), this rule might not apply. However, the evidence here rules out such possibilities, as the trajectory’s failure explicitly links the missing output to the absence of `expand_account`.  
- **Tool Order Flexibility:** While the trajectory failed due to missing `expand_account`, other tool orders (e.g., `expand_account` before `expand_period`/`expand_store`) might still succeed. The rule does not dictate order but emphasizes the necessity of `expand_account`.

**Citation:**  
Trajectory **R18** (step 4) shows that publication failed due to missing `account_expanded`, which was not generated because `expand_account` was not called. This confirms that `expand_account` is required for the deliverable.

## Purpose
Ensure `account_expanded` is available before publication by delegating to the shared group expansion skill.

## When to Use
When the deliverable requires `account_expanded` and it is not already present in `available_outputs`.

## Inputs / Expected Context
- `available_outputs` must not include `account_expanded`.
- `base_worksheet` must contain required inputs for expansion (e.g., `account_index`).

## Workflow
1. **Check Availability**: Use `inspect` to verify `account_expanded` is missing from `available_outputs`.
2. **Expand Account Group**: [reuse skill: expand-group | when: account expansion required | provides: account expansion]
3. **Verify Expansion**: Confirm `account_expanded` appears in `available_outputs` via `inspect`.
4. **Publish**: If only `account_expanded` is required, publish immediately after expansion.

## Verification
Check that `account_expanded` is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Single Group Expansion**: Only one group can be expanded per call. Multiple groups require sequential calls.
- **Prerequisite Check**: Ensure `base_worksheet` contains required inputs (e.g., `account_index`) before expansion.
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate.

## Output
The `account_expanded` group as a standalone output.
