---
name: dependency-r11-r10
description: |
  Map Lines After Expanding Store, Reusing Account Index, and Expanding Period
---

# Map Lines After Expanding Store, Reusing Account Index, and Expanding Period

## Purpose
Generate `mapped_rows` by expanding store and period groups, reusing pre-built `account_index` through a shared operation, and applying mapping logic.

## When to Use
When the deliverable requires `mapped_rows` and `account_expanded`/`dictionary_attached` are pre-supplied in starting_stock.

## Inputs / Expected Context
- `account_expanded` (from supplier batch)
- `dictionary_attached` (account dictionary)
- `starting_stock` containing base worksheet data

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: account_index needed | provides: account_index mapping]
2. Apply `expand_store` to unlock `source_rows`
3. Apply `expand_period` to finalize source data structure
4. Execute `map_lines` to generate `mapped_rows`
5. Publish when `mapped_rows` meets deliverable requirements

## Verification
- Confirm `account_index` is available via reuse reference
- Validate `mapped_rows` output matches expected schema
- Ensure no processing voids occurred during expansion/mapping

## Constraints / Guardrails
- Requires `dictionary_attached` in starting_stock for reuse reference
- Fails if `account_expanded` is not pre-supplied
- Cannot reuse `apply-index-accounts-tool` if already completed in this worksheet

## Output
`mapped_rows` (reporting-line detail with account mappings)
