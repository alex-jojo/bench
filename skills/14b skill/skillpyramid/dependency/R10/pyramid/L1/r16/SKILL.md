---
name: dependency-r10-r16
description: |
  Index accounts before mapping lines using shared operation
---

# Index Accounts Before Mapping Lines

## Purpose
Ensure `account_index` is generated via shared operation before executing `map_lines`.

## When to Use
When `map_lines` is required and `source_rows`/`dictionary_attached` are available but `account_index` is missing.

## Inputs / Expected Context
- `source_rows` (from `expand_account`)
- `dictionary_attached` (from `load_dictionary`)

## Workflow
1. [reuse skill: index-accounts-for-account-index | when: account index needed | provides: account_index]

## Verification
Check that `account_index` is present in the worksheet after execution

## Constraints / Guardrails
- Requires `source_rows` and `dictionary_attached` to be available before reuse
- Fails if prerequisites are missing (e.g., `dictionary_attached` not attached or `source_rows` not expanded)

## Output
`account_index` (mapping of source account codes to supplier record keys)
