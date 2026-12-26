---
name: dependency-r03-r16
description: |
  Index accounts using the expanded account group to prepare for mapping lines with account expansion
---

# Index Accounts Before Mapping Lines with Account Expansion

## Purpose
Index accounts using the expanded account group to prepare for mapping lines to reporting structures.

## When to Use
Use this operation when mapping lines requires an account index built from expanded account data.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must be available from a prior `expand-account` operation.
- The `dictionary_attached` output must be present for proper account mapping.

## Workflow
1. [reuse skill: expand-account | when: index_accounts | provides: account_expanded]
2. Apply the `index_accounts` tool to the worksheet using the available `account_expanded` data.
3. Verify that `account_index` is now available in `available_outputs`.

## Verification
Check that `account_index` is present in `available_outputs` after executing the `index_accounts` tool with expanded account data.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure `account_expanded` is already available before invoking this step.
- The `dictionary_attached` output must be present for successful indexing.

## Output
The `account_index` output, which links source accounts to supplier record keys for mapping operations.
