---
name: expand-account
description: |
  Expand the account group to generate the `account_expanded` output, which is required for subsequent processing steps like mapping or indexing.
---

# Expand Account Group

## Purpose
Expand the account group to generate the `account_expanded` output, which is required for subsequent processing steps like mapping or indexing.

## When to Use
Use this operation when the worksheet requires the account group to be expanded to expose account-level data for further processing.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must not already be present in `available_outputs`.

## Workflow
1. [reuse skill: expand-account | when: account expansion required | provides: account_expanded]
2. Apply the `expand_account` tool to the worksheet.
3. Verify that `account_expanded` is now available in `available_outputs`.

## Verification
Check that `account_expanded` is present in `available_outputs` after executing the `expand_account` tool.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure that `account_expanded` is not already present before invoking this step.

## Output
The `account_expanded` output, which exposes the account group for further processing.
