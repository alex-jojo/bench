---
name: period-expansion-requires-account-expansion
description: |
  Ensure period expansion is completed before publication by reusing account expansion as a prerequisite.
---

# Period Expansion Requires Account Expansion

## Purpose
Ensure period expansion is completed before publication by reusing account expansion as a prerequisite.

## When to Use
Use this operation when the worksheet requires period expansion (`period_expanded`) for publication, and account expansion (`account_expanded`) is a prerequisite.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `period_expanded` output must not already be present in `available_outputs`.
- The `account_expanded` output must be available via reuse or prior processing.

## Workflow
1. [reuse skill: expand-account | when: account expansion required | provides: account_expanded]
2. Apply the `expand_period` tool to the worksheet.
3. Verify that `period_expanded` is now available in `available_outputs`.

## Verification
Check that `period_expanded` is present in `available_outputs` after executing `expand_period` and that `account_expanded` was successfully reused.

## Constraints / Guardrails
- This operation is single-use. Applying it again will void the candidate.
- Ensure that `period_expanded` is not already present before invoking this step.
- Account expansion must be available via reuse or prior processing.

## Output
The `period_expanded` output, which exposes the period group for further processing.
