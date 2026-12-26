---
name: dependency-r03-r02
description: |
  Expand account group to generate account_expanded output for source code materialization
---

# Account Expansion for Source Code Materialization

## Purpose
Expand the account group to generate the `account_expanded` output, which is required for materializing source account codes on records.

## When to Use
Use this operation when the worksheet requires the account group to be expanded to expose account-level data for further processing, and `account_expanded` is not already present in `available_outputs`.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must not already be present in `available_outputs`.

## Workflow
1. [reuse skill: expand-account | when: account_expanded missing | provides: account_expanded]
2. Verify that `account_expanded` is now available in `available_outputs`.

## Verification
Check that `account_expanded` is present in `available_outputs` after executing the `expand_account` tool via reuse.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure that `account_expanded` is not already present before invoking this step.
- Depends on the `expand-account` skill being available in the toolset.

## Output
The `account_expanded` output, which exposes the account group for further processing.
