---
name: dependency-r10-r14
description: |
  Ensure account index is available before attaching dictionary
---

# Avoid Loading Dictionary Before Account Indexing

## Purpose
Prevent invalid application of `load_dictionary` by ensuring `account_index` is generated first through a reusable indexing operation.

## When to Use
When verifying workflow sequences that involve `load_dictionary` and `index_accounts`, particularly after operations like `expand_store`.

## Inputs / Expected Context
- `source_rows` (from `expand_account`)
- `dictionary_attached` (from `load_dictionary`)

## Workflow
1. [reuse skill: index-accounts-for-account-index | when: generate account index | provides: account_index]
2. Confirm `account_index` is available in `available_outputs` before applying `load_dictionary`

## Verification
Check that `account_index` exists in the worksheet before attempting `load_dictionary` execution.

## Constraints / Guardrails
- Requires `account_index` to be present before `load_dictionary` can be applied
- Fails if `source_rows` or `dictionary_attached` are missing from context
- Cannot override the prerequisite dependency between indexing and dictionary attachment

## Output
Valid workflow sequence ensuring `account_index` precedes `load_dictionary` execution
