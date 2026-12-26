---
name: dependency-r02-r18
description: |
  Provisional Skill: Account Expansion for Handoff Deliverables
---

### Provisional Skill: Account Expansion for Handoff Deliverables

**Supported Rule**:  
When the required deliverable is `account_expanded` (e.g., "Hand off the worksheet with original source account codes materialized"), **expanding the account group** via `expand_account` is necessary to generate the required output. This is evidenced by the failure in trajectory **R18**, where expanding `period` and `store` groups did not satisfy the publication requirement, as `account_expanded` was missing from `available_outputs` at publication time.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_expanded` and the starting stock includes prerequisites like `account_index` and `dictionary_attached` (as in R18). The failure to publish in R18 confirms that `account_expanded` is a mandatory precondition for successful publication in this context.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Expanding non-account groups (e.g., `period`, `store`) alone is insufficient to meet a deliverable requiring `account_expanded`. Trajectory R18’s rejected publication after expanding `period` and `store` confirms this.  
- **Untested**: Whether `expand_account` could succeed if prerequisites (e.g., `account_index`, `dictionary_attached`) are already present. The trajectory does not test this directly, as `expand_account` was never invoked.

**Alternative Explanations**:  
The failure in R18 might also stem from missing prerequisites for `expand_account` (e.g., incomplete account indexing or dictionary attachment). However, the starting stock explicitly lists `account_index` and `dictionary_attached`, so this is unlikely. The skill remains focused on the necessity of `account_expanded` for the deliverable, preserving alternative dependencies (e.g., resource constraints, order of operations) as unresolved cases.

## Workflow
1. [reuse skill: index-accounts-map-lines | when: deliverable requires mapped_rows | provides: account_index and mapped_rows]
2. Apply `expand_account` to produce `account_expanded`

## Verification
Confirm `account_expanded` appears in `available_outputs` after both steps complete.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot be applied if `account_expanded` already exists
- Avoids redundant operations by assuming no prior account expansion
- Depends on successful execution of `index-accounts-map-lines` for prerequisites
