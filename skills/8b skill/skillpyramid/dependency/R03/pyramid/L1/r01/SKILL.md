---
name: dependency-r03-r01
description: |
  Direct Expansion for Store Key Materialization with Account Prerequisite
---

# Direct Expansion for Store Key Materialization with Account Prerequisite

## Purpose
Provisionally expand the account group to generate `account_expanded` and directly expand the store group to fulfill the `store_expanded` deliverable.

## When to Use
Use this operation when the worksheet requires `store_expanded` as the sole deliverable, with the base worksheet already containing the supplier's batch and no intermediate processing needed.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must not already be present in `available_outputs`.
- The `store_expanded` output must not already be present in `available_outputs`.

## Workflow
1. [reuse skill: expand-account | when: account expansion needed | provides: account_expanded]
2. Apply the `expand_store` tool to the worksheet.
3. Verify that `store_expanded` is now available in `available_outputs`.
4. Publish the deliverable `store_expanded`.

## Verification
Check that `account_expanded` and `store_expanded` are present in `available_outputs` after executing the required tools.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure `account_expanded` is not already present before invoking this step.
- Ensure `store_expanded` is not already present before invoking `expand_store`.

## Output
The `store_expanded` output, which satisfies the deliverable requirement directly via store group expansion.
