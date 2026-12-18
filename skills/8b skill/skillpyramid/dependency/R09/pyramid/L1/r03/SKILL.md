---
name: dependency-r09-r03
description: |
  Generate account expansion output by delegating to the atomic group expansion skill.
---

# Account Expansion

## Purpose
Produce the `account_expanded` output by delegating to the atomic group expansion operation.

## When to Use
When the deliverable explicitly requires `account_expanded` and no other tool in the workflow can generate it.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for the account group expansion.

## Workflow
[reuse skill: expand-group | when: account expansion needed | provides: store_expanded/period_expanded/account_expanded]
1. Trigger the `expand-group` skill with the "account" group parameter.
2. The skill applies `expand_account` to generate `account_expanded`.
3. Verify `account_expanded` appears in `available_outputs`.

## Verification
Confirm `account_expanded` is available in `available_outputs` after the expansion operation.

## Constraints / Guardrails
- Only valid for explicitly requested `account_expanded` output.
- The account group must be the outermost remaining group.
- This operation is single-use and voids the candidate if reapplied.

## Output
The `account_expanded` group expansion output as required by the deliverable.
