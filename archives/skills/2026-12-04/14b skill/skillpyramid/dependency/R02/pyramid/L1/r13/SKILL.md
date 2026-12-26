---
name: dependency-r02-r13
description: |
  Account Expansion Dependency with Reused Indexing Workflow
---

### Account Expansion Dependency

**Supported Rule**:  
Expanding an account group (`expand_account`) requires the `account_index` and `mapped_rows` to be established first via the shared workflow. The trajectory shows that attempting `expand_account` without these prerequisites caused a voided candidate (step 4), confirming dependency on prior indexing and mapping.

**Applicability**:  
This rule applies when the worksheet lacks `account_index` and `mapped_rows` in `available_outputs` before calling `expand_account`. The failure in R13 confirms that missing these prerequisites invalidates the operation.

**Unresolved Cases**:  
- Whether `period_expanded` (successfully applied in step 2) interacts with `expand_account` remains untested.  
- The role of `load_dictionary` in enabling or conflicting with `expand_account` is unclear.  

**Observations**:  
- In R13, `expand_period` succeeded but `expand_account` failed, establishing that `account_index` and `mapped_rows` were missing.  
- The terminal state shows `account_expanded` was never produced, confirming the failure to meet the required output.  

## Workflow
1. [reuse skill: index-accounts-map-lines | when: account index and mapped rows needed | provides: account index and mapped rows]
2. Apply `expand_account` to produce `account_expanded`

## Verification
Confirm `account_expanded` appears in `available_outputs` after both steps complete.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present (via reused skill)
- Cannot be applied if `account_expanded` already exists
- Avoids redundant operations by assuming no prior indexing/mapping
- `expand_account` depends on successful completion of the reused skill

## Output
`account_expanded` with account group expanded based on indexed accounts and mapped rows
