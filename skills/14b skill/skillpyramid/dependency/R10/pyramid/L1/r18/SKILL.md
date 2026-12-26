---
name: dependency-r10-r18
description: |
  Provisional Skill for Work Order `ledger-r10-training-18` with prerequisite validation
---

### Provisional Skill for Work Order `ledger-r10-training-18`

**Supported Rule:**  
To achieve the required output `account_expanded`, the **`expand_account`** tool must be applied after validating prerequisites. This is inferred from the work order's target and the fact that `account_expanded` is explicitly listed as the required output. The trajectory shows that the publication failed when `expand_account` was unapplied, confirming its necessity.

**Observations Establishing Applicability:**  
- The work order explicitly requires `account_expanded` as the deliverable.  
- In trajectory **R18**, the agent failed to apply `expand_account`, leading to a failed publication. This confirms that the required output was unmet without using `expand_account`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `expand_account` would succeed if prerequisites like `account_index` or `dictionary_attached` are satisfied.  
- **Ruled Out:** Expanding `store` or `period` fulfills the requirement for `account_expanded` (trajectory R18 explicitly shows this does not occur).

**Alternative Explanations Preserved:**  
- The agent may have misordered steps (e.g., applying `expand_account` earlier).  
- The `account_index` or `dictionary_attached` might have been incomplete, but this is not confirmed by the trajectory.  

**Key Takeaway:**  
The required output `account_expanded` can only be achieved by applying `expand_account` after validating prerequisites.

# Workflow with Prerequisite Validation

## Purpose
Execute the `expand_account` tool to produce `account_expanded` only after validating that prerequisites (e.g., `account_index`, `dictionary_attached`) are satisfied.

## When to Use
- When the work order explicitly requires `account_expanded` as the deliverable.
- Before applying `expand_account` to ensure prerequisites are met.

## Inputs / Expected Context
- Current worksheet state (including `available_outputs`, `starting_stock`, and remaining work units).
- Target operation: `expand_account` with prerequisites such as `account_index` and `dictionary_attached`.

## Workflow
[reuse skill: inspect-and-validate-prerequisites | when: before applying expand_account | provides: ensures prerequisites like account_index and dictionary_attached are present]
1. Apply `expand_account` to produce `account_expanded` only if prerequisites are validated.

## Verification
- Confirm that `inspect-and-validate-prerequisites` was used to check for `account_index` and `dictionary_attached` before applying `expand_account`.
- Ensure `account_expanded` is produced as the deliverable.

## Constraints / Guardrails
- Operations with unmet prerequisites (e.g., missing `account_index`) must be skipped to avoid voiding the candidate.
- Redundant inspections or operations that do not contribute to the deliverable should be avoided.

## Output
The worksheet state with `account_expanded` produced after validating prerequisites, preventing irreversible failures and ensuring dependency-compliant processing.
