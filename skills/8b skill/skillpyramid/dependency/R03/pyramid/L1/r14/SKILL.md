---
name: dependency-r03-r14
description: |
  Validate dictionary attachment and avoid redundant loading using account expansion.
---

# Dictionary Attachment Validation

## Purpose
Ensure the dictionary is attached without redundant operations by leveraging account expansion prerequisites.

## When to Use
Use this operation when verifying dictionary attachment status in workflows that require account-level data expansion.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `dictionary_attached` output must be checked against `starting_stock`.
- The `account_expanded` output must be available through a prior reuse of `expand-account`.

## Workflow
1. [reuse skill: expand-account | when: account expansion required | provides: account_expanded]
2. Verify `dictionary_attached` exists in `starting_stock` before applying `load_dictionary`.
3. If `dictionary_attached` is already present, void the candidate to prevent redundancy.

## Verification
Confirm `account_expanded` is available from the `expand-account` reuse and that `load_dictionary` is skipped when `dictionary_attached` is present.

## Constraints / Guardrails
- This operation is single-use. Applying `load_dictionary` after `dictionary_attached` is present voids the candidate.
- Ensure `expand-account` is invoked before this step to satisfy prerequisites.

## Output
A validated state confirming dictionary attachment status with no redundant operations.
