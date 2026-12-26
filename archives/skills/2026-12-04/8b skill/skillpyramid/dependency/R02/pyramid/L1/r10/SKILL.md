---
name: dependency-r02-r10
description: |
  Generate mapped_rows by expanding store and account groups, indexing accounts, and mapping lines.
---

# Generate Mapped Rows

## Purpose
Produce `mapped_rows` by expanding store and account groups, indexing accounts, and mapping original postings to reporting lines.

## When to Use
- The deliverable requires `mapped_rows` with store and account-level data unlocked.
- The worksheet includes `period_expanded` and `dictionary_attached` in starting_stock.
- No pre-existing `mapped_rows` is available.

## Inputs / Expected Context
- A worksheet with `period_expanded` and `dictionary_attached` preloaded.
- Sufficient work units to execute `expand_store`, `index_accounts`, `expand_account`, `map_lines`, and `publish`.

## Workflow
1. [reuse skill: expand-group-to-expanded-output | when: expand store | provides: store_expanded]
2. Index accounts (`index_accounts`) to link source accounts to supplier records.
3. Expand the account group (`expand_account`) to access detailed account data.
4. Map lines (`map_lines`) to assign reporting lines to original postings.
5. Publish (`publish`) the worksheet once `mapped_rows` is available.

## Verification
- Confirm `store_expanded` and `account_expanded` are present after expansion steps.
- Ensure `mapped_rows` is generated and `publish` completes without voiding the candidate.

## Constraints / Guardrails
- Requires `period_expanded` and `dictionary_attached` in starting_stock.
- Cannot omit `index_accounts` or `expand_account` for accurate mapping.
- If `mapped_rows` is already present, `map_lines` is redundant.

## Output
The worksheet containing `mapped_rows` and the deliverable is published as-is.
