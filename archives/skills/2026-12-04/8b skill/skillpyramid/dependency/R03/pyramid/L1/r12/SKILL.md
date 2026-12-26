---
name: dependency-r03-r12
description: |
  Avoid redundant operations by checking supplier batch presence and prerequisite dependencies before applying index_accounts
---

# Avoiding Redundant Operations with Supplier Batches and Account Expansion

## Purpose
Prevent redundant operations by verifying supplier batch presence and prerequisite dependencies before applying index_accounts, ensuring workflow integrity.

## When to Use
Use this operation when processing supplier batches that may already contain required outputs like account_index or mapped_rows, and when index_accounts is needed but requires proper prerequisites.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must be generated via [reuse skill: expand-account | when: account group needs expansion | provides: account_expanded] before proceeding.
- The `mapped_rows` output must be available for index_accounts to function correctly.

## Workflow
1. [reuse skill: expand-account | when: account group needs expansion | provides: account_expanded]
2. Inspect `available_outputs` to confirm absence of `account_index` and presence of `mapped_rows`.
3. Apply the `index_accounts` tool to the worksheet.
4. Verify that `account_index` is now available in `available_outputs`.

## Verification
Check that `account_expanded` was generated from the reuse of `expand-account` and that `account_index` appears in `available_outputs` after `index_accounts` execution.

## Constraints / Guardrails
- This operation is single-use. Applying `index_accounts` after supplier batch redundancy or missing prerequisites will void the candidate.
- Ensure `account_expanded` is generated before this step, as it is a prerequisite for downstream processing.
- Do not skip `map_lines` to ensure `mapped_rows` is available for `index_accounts`.

## Output
The `account_index` output, generated via valid execution of `index_accounts` after confirming supplier batch absence and prerequisite availability.
