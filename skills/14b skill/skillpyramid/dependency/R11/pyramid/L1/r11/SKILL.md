---
name: dependency-r11-r11
description: |
  Store Expansion Prerequisites with Delegated Indexing
---

# Store Expansion Prerequisites with Delegated Indexing

## Purpose
Identify prerequisites for `expand_store` operations while delegating account indexing to a reusable skill, ensuring proper preparation of worksheet data.

## When to Use
When analyzing why `expand_store` fails due to unmet prerequisites, particularly after completing `index_accounts` and `load_dictionary` but before mapping or aggregation.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account_index required | provides: account_index mapping]
2. Attempt `expand_store` operation
3. Observe if void occurs due to missing `mapped_rows` or `store_totals`
4. Publish findings about unmet prerequisites for downstream operations

## Verification
- Confirm `account_index` is present via reuse reference
- Validate `expand_store` void occurs as described in original trajectory
- Ensure no direct `index_accounts` tool application remains in this skill

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet
- Does not resolve `expand_store` voids directly

## Output
Analysis of why `expand_store` requires `mapped_rows` or `store_totals` before successful execution
